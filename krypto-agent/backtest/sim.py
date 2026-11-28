"""Backtest-Motor: spielt Regeln über alte Kurse durch, mit Gebühren, Kursrutsch und USDC-Zins.

Alles in USDC. Kein Blick in die Zukunft: Ein Signal entsteht aus dem Schlusskurs
einer Kerze, gehandelt wird erst zum Eröffnungskurs der nächsten.
"""
from handel import strategie

JAHR = 365 * 86400


# ---------- Daten aufbereiten ----------
def tagesbalken(k15):
    """15-Minuten-Kerzen -> Tageskerzen (UTC). Unvollständiger letzter Tag fällt weg."""
    tage, akt = [], None
    for t, o, h, l, c in k15:
        tag = t - t % 86400
        if akt is None or akt[0] != tag:
            if akt:
                tage.append(tuple(akt))
            akt = [tag, o, h, l, c]
        else:
            akt[2] = max(akt[2], h)
            akt[3] = min(akt[3], l)
            akt[4] = c
    return tage


def ausrichten(reihen):
    """{coin: [(t,o,h,l,c)]} -> (zeiten, {coin: {"o":[..],"h":[..],"l":[..],"c":[..]}}), nur gemeinsame Zeiten."""
    gemeinsam = None
    for r in reihen.values():
        z = {b[0] for b in r}
        gemeinsam = z if gemeinsam is None else gemeinsam & z
    zeiten = sorted(gemeinsam)
    k = {}
    for coin, r in reihen.items():
        nach_zeit = {b[0]: b for b in r}
        k[coin] = {n: [nach_zeit[t][i] for t in zeiten] for i, n in ((1, "o"), (2, "h"), (3, "l"), (4, "c"))}
    return zeiten, k


def sma(werte, n):
    """Gleitender Durchschnitt; None, solange weniger als n Werte da sind."""
    erg, summe = [], 0.0
    for i, w in enumerate(werte):
        summe += w
        if i >= n:
            summe -= werte[i - n]
        erg.append(summe / n if i >= n - 1 else None)
    return erg


# ---------- Regeln: liefern je Kerze die Zielanteile {coin: anteil} ----------
def nur_usdc(k):
    n = len(next(iter(k.values()))["c"])
    return [{} for _ in range(n)]


def halten(k, coin):
    return [{coin: 1.0} for _ in k[coin]["c"]]


def rebalancing(k, coins, anteil):
    """Fester Coin-Anteil, Rest USDC. Der Motor gleicht aus, wenn die Abweichung zu groß wird."""
    n = len(k[coins[0]]["c"])
    return [{c: anteil / len(coins) for c in coins} for _ in range(n)]


def regime(k, coins, tage, band=0.0, anteil=1.0):
    """Standard = USDC. Coin nur halten, solange der Kurs über seinem `tage`-Durchschnitt liegt.
    `band`: erst rein bei Durchschnitt*(1+band), erst raus bei Durchschnitt*(1-band) (weniger Hin und Her)."""
    n = len(k[coins[0]]["c"])
    drin = {c: False for c in coins}
    mittel = {c: sma(k[c]["c"], tage) for c in coins}
    ziele = []
    for i in range(n):
        z = {}
        for c in coins:
            drin[c] = strategie.regime(k[c]["c"][i], mittel[c][i], band, drin[c])   # dieselbe Regel wie im Käufer
            if drin[c]:
                z[c] = anteil / len(coins)
        ziele.append(z)
    return ziele


def momentum(k, coins, tage, rueckblick=30, anteil=1.0):
    """Hält nur den stärksten Coin der letzten `rueckblick` Tage, wenn er im Plus und über dem Durchschnitt ist."""
    n = len(k[coins[0]]["c"])
    mittel = {c: sma(k[c]["c"], tage) for c in coins}
    ziele = []
    for i in range(n):
        bester, wert = None, 0.0
        for c in coins:
            if i < rueckblick or mittel[c][i] is None or k[c]["c"][i] <= mittel[c][i]:
                continue
            r = k[c]["c"][i] / k[c]["c"][i - rueckblick] - 1
            if r > wert:
                bester, wert = c, r
        ziele.append({bester: anteil} if bester else {})
    return ziele


# ---------- Motor für Zielanteile (Tageskerzen) ----------
def simulieren(zeiten, k, ziele, von=0, bis=None, start=430.0, gebuehr=0.004, rutsch=0.0005,
               zins=0.06, toleranz=0.10):
    """Gibt {"kurve": [(t, wert)], "trades": n, "kosten": summe} zurück.
    `toleranz`: Umschichten erst, wenn ein Anteil um so viel vom Ziel abweicht (ganz raus immer)."""
    bis = len(zeiten) if bis is None else bis
    cash, menge = start, {c: 0.0 for c in k}
    kost, trades, kosten, kurve = gebuehr + rutsch, 0, 0.0, []
    ziel = None
    for i in range(von, bis):
        if ziel is not None:                                   # Signal von gestern, Handel zur Eröffnung
            wert = cash + sum(menge[c] * k[c]["o"][i] for c in k)
            delta = {c: ziel.get(c, 0.0) * wert - menge[c] * k[c]["o"][i] for c in k}
            for c in sorted(delta, key=delta.get):             # erst verkaufen, dann kaufen
                d, kurs = delta[c], k[c]["o"][i]
                ganz_raus = ziel.get(c, 0.0) == 0 and menge[c] > 0
                if abs(d) < toleranz * wert and not ganz_raus:
                    continue
                if d < 0:
                    stueck = menge[c] if ganz_raus else -d / kurs
                    cash += stueck * kurs * (1 - kost)
                    kosten += stueck * kurs * kost
                    menge[c] -= stueck
                else:
                    betrag = min(d, cash / (1 + kost))
                    if betrag < 1.0:
                        continue
                    cash -= betrag * (1 + kost)
                    kosten += betrag * kost
                    menge[c] += betrag / kurs
                trades += 1
        if i > von:
            cash *= (1 + zins) ** ((zeiten[i] - zeiten[i - 1]) / JAHR)   # Zins nur auf das USDC
        kurve.append((zeiten[i], cash + sum(menge[c] * k[c]["c"][i] for c in k)))
        ziel = ziele[i]
    return {"kurve": kurve, "trades": trades, "kosten": kosten}


# ---------- Kennzahlen ----------
def kennzahlen(kurve):
    start, ende = kurve[0][1], kurve[-1][1]
    jahre = max((kurve[-1][0] - kurve[0][0]) / JAHR, 1e-9)
    hoch, mdd = start, 0.0
    for _, w in kurve:
        hoch = max(hoch, w)
        mdd = max(mdd, 1 - w / hoch)
    return {"ende": ende, "gesamt": ende / start - 1, "pa": (ende / start) ** (1 / jahre) - 1,
            "mdd": mdd, "tief": min(w for _, w in kurve)}


def tot_ab(kurve, grenze):
    """Zeitpunkt, an dem die Todesgrenze gerissen worden wäre (oder None)."""
    for t, w in kurve:
        if w <= grenze:
            return t
    return None
