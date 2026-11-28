import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from backtest import sim
from handel.config import Config

TAG = 86400


def welt(kurse):
    """Tageskerzen aus Schlusskursen; Eröffnung = Schluss des Vortags."""
    zeiten = [i * TAG for i in range(len(kurse))]
    o = [kurse[0]] + kurse[:-1]
    return zeiten, {"eth": {"o": o, "h": [max(a, b) for a, b in zip(o, kurse)],
                            "l": [min(a, b) for a, b in zip(o, kurse)], "c": kurse}}


def test_tagesbalken_und_sma():
    k15 = [(t * 900, 10 + t, 12 + t, 9 + t, 11 + t) for t in range(96 * 2 + 5)]
    tage = sim.tagesbalken(k15)
    assert len(tage) == 2 and tage[0] == (0, 10, 12 + 95, 9, 11 + 95)      # angebrochener Tag fällt weg
    assert sim.sma([1, 2, 3, 4], 2) == [None, 1.5, 2.5, 3.5]


def test_usdc_bringt_nur_zins():
    z, k = welt([100.0] * 366)
    erg = sim.simulieren(z, k, sim.nur_usdc(k), start=430.0)
    assert abs(erg["kurve"][-1][1] - 430 * 1.06) < 0.01 and erg["trades"] == 0


def test_halten_kostet_eine_gebuehr_und_folgt_dem_kurs():
    z, k = welt([100.0, 100.0, 200.0])
    erg = sim.simulieren(z, k, sim.halten(k, "eth"), start=430.0, zins=0.0)
    assert erg["trades"] == 1
    assert abs(erg["kurve"][-1][1] - 430 / 1.0045 * 2) < 0.01               # Kauf am Tag 2 zur Eröffnung


def test_kein_blick_in_die_zukunft():
    # Kurs springt am letzten Tag: die Regel darf erst am Folgetag kaufen, also noch nichts halten
    z, k = welt([100.0] * 30 + [150.0])
    erg = sim.simulieren(z, k, sim.regime(k, ["eth"], 10), start=430.0, zins=0.0)
    assert erg["trades"] == 0 and erg["kurve"][-1][1] == 430.0


def test_regime_steigt_im_abwaertstrend_aus():
    hoch = [100.0 + i for i in range(60)]
    runter = [160.0 - 2 * i for i in range(60)]
    z, k = welt(hoch + runter)
    regel = sim.simulieren(z, k, sim.regime(k, ["eth"], 20), start=430.0, zins=0.0)
    halten = sim.simulieren(z, k, sim.halten(k, "eth"), start=430.0, zins=0.0)
    assert regel["trades"] == 2                                             # einmal rein, einmal raus
    assert regel["kurve"][-1][1] > halten["kurve"][-1][1]
    assert sim.kennzahlen(regel["kurve"])["mdd"] < sim.kennzahlen(halten["kurve"])["mdd"]


def test_aktuelle_regel_stop_und_todesgrenze():
    cfg = Config()
    # 15-min-Kerzen: Anstieg löst Kauf aus, dann Absturz -> Stop-Loss mit Verlust
    kurse = [100.0] * 16 + [100.5, 101.0, 101.5, 102.0] + [90.0] * 10
    zeiten = [i * 900 for i in range(len(kurse))]
    o = [kurse[0]] + kurse[:-1]
    k = {"eth": {"o": o, "h": [max(a, b) for a, b in zip(o, kurse)],
                 "l": [min(a, b) for a, b in zip(o, kurse)], "c": kurse}}
    erg = sim.aktuelle_regel(zeiten, k, cfg, zins=0.0)
    assert erg["trades"] == 2 and erg["tot"] is None
    verlust = cfg.startkapital - erg["kurve"][-1][1]
    assert 0.03 * 107 < verlust < 0.05 * 108                                # ca. 3 % von 25 % des Budgets + Kosten
    cfg2 = Config(todes_verlust=0.005)                                      # Grenze sehr eng -> Bot stirbt
    assert sim.aktuelle_regel(zeiten, k, cfg2, zins=0.0)["tot"] is not None


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f()
            print("ok", n)
