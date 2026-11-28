"""Backtest-Motor: spielt Regeln über alte Kurse durch, mit Gebühren, Kursrutsch und USDC-Zins.

Alles in USDC. Kein Blick in die Zukunft: Ein Signal entsteht aus dem Schlusskurs
einer Kerze, gehandelt wird erst zum Eröffnungskurs der nächsten.
"""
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
            m, kurs = mittel[c][i], k[c]["c"][i]
            if m is not None:
                if kurs > m * (1 + band):
                    drin[c] = True
                elif kurs < m * (1 - band):
                    drin[c] = False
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


# ---------- Die jetzige Bot-Regel (15-Minuten-Kerzen) ----------
def aktuelle_regel(zeiten, k, cfg, von=0, bis=None, rutsch=0.0005, zins=0.06, kurz=4, lang=16):
    """Bildet handel/bot.py nach: Mittel 1 h über Mittel 4 h (+Schwelle), Stop-Loss, Take-Profit,
    Positionsgröße, max. Positionen, Tageslimit, Trade-Limit, Abkühlzeit nach Verlust, Vorwarnstufe,
    Todesgrenze. NICHT nachgebildet: Nachrichten/Termine (keine alten Daten) und der Tausch."""
    bis = len(zeiten) if bis is None else bis
    coins = list(k)
    m_kurz = {c: sma(k[c]["c"], kurz) for c in coins}
    m_lang = {c: sma(k[c]["c"], lang) for c in coins}
    kost = cfg.gebuehr + rutsch
    cash, pos = cfg.startkapital, {}
    trades = kosten = serie = 0
    gesperrt_bis, tag, tagesstart, trades_heute, tot = 0, None, cfg.startkapital, 0, None
    kurve = []

    def verkaufen(c, kurs, t):
        nonlocal cash, trades, kosten, serie, gesperrt_bis, trades_heute
        p = pos.pop(c)
        erloes = p["menge"] * kurs * (1 - kost)
        cash += erloes
        kosten += p["menge"] * kurs * kost
        trades += 1
        trades_heute += 1
        if erloes < p["kosten"]:
            serie += 1
            gesperrt_bis = t + (cfg.abkuehlung_s if serie == 1 else cfg.abkuehlung_serie_s)
        else:
            serie = 0

    for i in range(von, bis):
        t = zeiten[i]
        if i > von:
            cash *= (1 + zins) ** ((t - zeiten[i - 1]) / JAHR)
        if t // 86400 != tag:
            tag, trades_heute = t // 86400, 0
            tagesstart = cash + sum(p["menge"] * k[c]["o"][i] for c, p in pos.items())
        for c in list(pos):                                    # Stop / Ziel innerhalb der Kerze
            p, o, h, l = pos[c], k[c]["o"][i], k[c]["h"][i], k[c]["l"][i]
            if l <= p["stop"]:
                verkaufen(c, min(o, p["stop"]), t)
            elif h >= p["ziel"]:
                verkaufen(c, max(o, p["ziel"]), t)
        eq = cash + sum(p["menge"] * k[c]["c"][i] for c, p in pos.items())
        if eq <= cfg.todesgrenze:
            for c in list(pos):
                verkaufen(c, k[c]["c"][i], t)
            eq, tot = cash, t
            kurve.append((t, eq))
            break
        kurve.append((t, eq))
        if (t < gesperrt_bis or eq <= cfg.vorwarnung or len(pos) >= cfg.max_offene_positionen
                or trades_heute >= cfg.max_trades_pro_tag
                or (eq - tagesstart) / tagesstart <= -cfg.tageslimit):
            continue
        for c in coins:
            if c in pos or m_lang[c][i] is None:
                continue
            kurs = k[c]["c"][i]
            if m_kurz[c][i] / m_lang[c][i] - 1 > cfg.trend_schwelle and kurs > m_kurz[c][i]:
                betrag = min(eq * cfg.max_position_anteil, cash)
                if betrag < 5.0:
                    break
                stueck = betrag / (1 + kost) / kurs
                cash -= betrag
                kosten += betrag - stueck * kurs
                pos[c] = {"menge": stueck, "kosten": betrag, "stop": kurs * (1 - cfg.stop_loss),
                          "ziel": kurs * (1 + cfg.take_profit)}
                trades += 1
                trades_heute += 1
                break
    return {"kurve": kurve, "trades": trades, "kosten": kosten, "tot": tot}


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
