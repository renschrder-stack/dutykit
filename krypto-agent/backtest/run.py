"""Backtest-Bericht. Start:
    python -m backtest.daten     # Kurse laden (einmalig, später nur Ergänzung)
    python -m backtest.run       # Bericht ausgeben

Vergleicht Regeln nach Gebühren gegen die zwei Messlatten "USDC liegen lassen" und "ETH halten".
"""
import statistics
import time
from calendar import timegm

from handel.config import Config

from . import daten, sim

AB = timegm((2021, 4, 1, 0, 0, 0))      # davor: Anlaufzeit für die Durchschnitte
COINSETS = [["btc"], ["eth"], ["btc", "eth"], ["btc", "eth", "sol"]]
TAGE = [20, 50, 100, 150, 200]
BAENDER = [0.0, 0.02, 0.05]


def _tag(t):
    return time.strftime("%Y-%m-%d", time.gmtime(t))


def _index(zeiten, t):
    return next(i for i, z in enumerate(zeiten) if z >= t)


def _zeile(name, erg, cfg, usdc_ende=None, eth_ende=None):
    kz = sim.kennzahlen(erg["kurve"])
    tot = erg.get("tot") or sim.tot_ab(erg["kurve"], cfg.todesgrenze)
    urteil = ""
    if usdc_ende is not None:
        urteil = ("schlägt beide" if kz["ende"] > max(usdc_ende, eth_ende) else
                  "schlägt nur USDC" if kz["ende"] > usdc_ende else
                  "schlägt nur ETH" if kz["ende"] > eth_ende else "schlechter als beide")
    print(f"{name:38s} {kz['ende']:8.0f} {kz['pa']*100:+7.1f} % {kz['mdd']*100:6.0f} % {kz['tief']:7.0f} "
          f"{erg['trades']:6d} {erg['kosten']:7.0f}  {('ja, ' + _tag(tot)) if tot else 'nein':15s} {urteil}")
    return kz


def _kopf(titel):
    print(f"\n{titel}")
    print(f"{'Regel':38s} {'Ende':>8s} {'pro Jahr':>9s} {'Einbruch':>8s} {'Tief':>7s} {'Trades':>6s} "
          f"{'Kosten':>7s}  {'Todesgrenze?':15s} Urteil")
    print("-" * 122)


def _jahre(zeiten, von):
    """[(jahr, von_index, bis_index)] für alle Kalenderjahre ab `von`."""
    erg, i = [], von
    while i < len(zeiten):
        jahr = time.gmtime(zeiten[i]).tm_year
        ende = timegm((jahr + 1, 1, 1, 0, 0, 0))
        j = next((x for x in range(i, len(zeiten)) if zeiten[x] >= ende), len(zeiten))
        erg.append((jahr, i, j))
        i = j
    return erg


def _raster(k):
    for coins in COINSETS:
        for tage in TAGE:
            for band in BAENDER:
                yield (f"{'+'.join(coins)} {tage}T Band {band*100:.0f}%",
                       sim.regime(k, coins, tage, band))


def _note(erg):
    kz = sim.kennzahlen(erg["kurve"])
    return kz["pa"] / max(kz["mdd"], 0.05)          # Ertrag pro Jahr je Einbruch


def bericht():
    cfg = Config()
    roh = {c: daten.laden(c) for c in daten.SYMBOLE}
    if not all(roh.values()):
        raise SystemExit("Keine Kursdaten. Erst: python -m backtest.daten")
    zt, kt = sim.ausrichten({c: sim.tagesbalken(r) for c, r in roh.items()})
    von = _index(zt, AB)
    S = dict(start=cfg.startkapital, gebuehr=cfg.gebuehr)
    print(f"Zeitraum {_tag(zt[von])} bis {_tag(zt[-1])}, Start {cfg.startkapital:.0f} USDC, "
          f"Gebühr {cfg.gebuehr*100:.1f} % + 0,05 % Kursrutsch je Order, 6 % Zins auf ruhendes USDC.")
    print(f"Todesgrenze {cfg.todesgrenze:.0f} USDC. Kurse: Binance gegen USDT (praktisch gleich USDC).")

    # --- 1. Messlatten und Regeln über den ganzen Zeitraum ---
    _kopf("1) Ganzer Zeitraum")
    usdc = _zeile("USDC liegen lassen (Messlatte)", sim.simulieren(zt, kt, sim.nur_usdc(kt), von, **S), cfg)
    eth = _zeile("ETH halten (Messlatte)", sim.simulieren(zt, kt, sim.halten(kt, "eth"), von, **S), cfg)
    M = dict(usdc_ende=usdc["ende"], eth_ende=eth["ende"])
    _zeile("BTC halten", sim.simulieren(zt, kt, sim.halten(kt, "btc"), von, **S), cfg, **M)
    _zeile("Rebalancing 50 % BTC+ETH / 50 % USDC",
           sim.simulieren(zt, kt, sim.rebalancing(kt, ["btc", "eth"], 0.5), von, **S), cfg, **M)
    for name, ziele in [
        ("Regime BTC+ETH, 100 Tage, Band 2 %", sim.regime(kt, ["btc", "eth"], 100, 0.02)),
        ("Regime BTC+ETH, 200 Tage, Band 2 %", sim.regime(kt, ["btc", "eth"], 200, 0.02)),
        ("Regime nur BTC, 100 Tage, Band 2 %", sim.regime(kt, ["btc"], 100, 0.02)),
        ("Regime nur ETH, 100 Tage, Band 2 %", sim.regime(kt, ["eth"], 100, 0.02)),
        ("Regime BTC+ETH 100 T, nur halbes Budget", sim.regime(kt, ["btc", "eth"], 100, 0.02, 0.5)),
        ("Momentum BTC/ETH/SOL, 100 Tage", sim.momentum(kt, ["btc", "eth", "sol"], 100)),
    ]:
        _zeile(name, sim.simulieren(zt, kt, ziele, von, **S), cfg, **M)
    coins = [n.split("_")[0] for n in cfg.paare]
    _zeile(f"REGEL DES KÄUFERS ({'+'.join(coins)}, {cfg.trend_tage} T, {cfg.coin_anteil*100:.0f} %)",
           sim.simulieren(zt, kt, sim.regime(kt, coins, cfg.trend_tage, cfg.band, cfg.coin_anteil), von, **S),
           cfg, **M)

    # --- 2. Wie stark hängt das Ergebnis von den Einstellungen ab? ---
    enden = [(sim.kennzahlen(sim.simulieren(zt, kt, z, von, **S)["kurve"])["ende"], n) for n, z in _raster(kt)]
    enden.sort()
    print(f"\n2) Regime-Regel mit {len(enden)} verschiedenen Einstellungen (Coins, Tage, Band)")
    print(f"   schlechteste: {enden[0][0]:.0f} USDC ({enden[0][1]})")
    print(f"   mittlere:     {statistics.median(e for e, _ in enden):.0f} USDC")
    print(f"   beste:        {enden[-1][0]:.0f} USDC ({enden[-1][1]})")
    print(f"   besser als USDC liegen lassen ({usdc['ende']:.0f}): "
          f"{sum(e > usdc['ende'] for e, _ in enden)} von {len(enden)}")
    print(f"   besser als ETH halten ({eth['ende']:.0f}): "
          f"{sum(e > eth['ende'] for e, _ in enden)} von {len(enden)}")

    # --- 3. Ehrlicher Test: Einstellung nur mit Daten der Vergangenheit wählen ---
    print("\n3) Schritt-für-Schritt-Test: Einstellung wird jedes Jahr nur aus den Jahren davor gewählt")
    wert = {"regel": cfg.startkapital, "usdc": cfg.startkapital, "eth": cfg.startkapital}
    jahre = [j for j in _jahre(zt, von) if j[0] > time.gmtime(zt[von]).tm_year]
    wf_von = jahre[0][1]
    print(f"   {'Jahr':6s} {'gewählte Einstellung':28s} {'Regel':>9s} {'USDC':>9s} {'ETH halten':>11s}")
    tief = cfg.startkapital
    for jahr, a, b in jahre:
        name, ziele = max(_raster(kt), key=lambda nz: _note(sim.simulieren(zt, kt, nz[1], von, a, **S)))
        erg = {"regel": sim.simulieren(zt, kt, ziele, a, b, start=wert["regel"], gebuehr=cfg.gebuehr),
               "usdc": sim.simulieren(zt, kt, sim.nur_usdc(kt), a, b, start=wert["usdc"], gebuehr=cfg.gebuehr),
               "eth": sim.simulieren(zt, kt, sim.halten(kt, "eth"), a, b, start=wert["eth"], gebuehr=cfg.gebuehr)}
        tief = min(tief, min(w for _, w in erg["regel"]["kurve"]))
        r = {n: e["kurve"][-1][1] / wert[n] - 1 for n, e in erg.items()}
        wert = {n: e["kurve"][-1][1] for n, e in erg.items()}
        print(f"   {jahr:<6d} {name:28s} {r['regel']*100:+8.1f}% {r['usdc']*100:+8.1f}% {r['eth']*100:+10.1f}%")
    print(f"   Ende ab {_tag(zt[wf_von])}: Regel {wert['regel']:.0f} USDC | USDC liegen lassen {wert['usdc']:.0f} | "
          f"ETH halten {wert['eth']:.0f}   (tiefster Stand der Regel: {tief:.0f}, Todesgrenze {cfg.todesgrenze:.0f})")
    return {"usdc": usdc, "eth": eth, "wf": wert}


if __name__ == "__main__":
    bericht()
