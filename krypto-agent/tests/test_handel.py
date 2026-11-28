import sys
import tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sammler import db
from handel import konto, kraken
from handel.config import Config
from handel.bot import schritt
from handel.pruefung import pruefrunde

NIX = lambda con: None
# Mittag UTC, weit weg von Fed-/EZB-Terminen
T0 = 1_800_000_000 - (1_800_000_000 % 86400) + 12 * 3600


def frische_welt(**kw):
    con = db.verbinden(":memory:")
    # Testwelt: 700 USDC Budget, Todesgrenze 600, Vorwarnung 640
    kw = dict(dict(startkapital=700.0, todes_verlust=100 / 700, vorwarn_verlust=60 / 700), **kw)
    cfg = Config(lockdatei=None, **kw)
    konto.init(con, cfg)
    for name, w in [("fear_greed", 50.0), ("marktkap_aenderung_24h_pct", 0.5), ("kraken_stoerung", 0.0)]:
        db.messwert_speichern(con, name, w, "test", zeit=T0 - 60)  # ruhige Marktlage, frisch
    return con, cfg


def verlauf(con, name, start, ende, jetzt):
    """Steigender Kurs über 4,5 h, alle 15 min ein Punkt."""
    n = 18
    for i in range(n + 1):
        t = jetzt - int((n - i) * 900)
        w = start + (ende - start) * i / n
        con.execute("INSERT INTO messwerte (name,wert,zeit,quelle) VALUES (?,?,?,?)", (name, w, t, "t"))
    con.commit()


def test_signatur_beispiel_aus_kraken_doku():
    sec = "kQH5HW/8p1uGOVjbgWA7FunAmGO8lsSUXNsu3eow76sz84Q18fWxnyRzBHCd3pd5nE9qa99HAZtuZuj6F1huXg=="
    post = "nonce=1616492376594&ordertype=limit&pair=XBTUSD&price=37500&type=buy&volume=1.25"
    s = kraken.signatur(sec, "/0/private/AddOrder", 1616492376594, post)
    assert s == "4/dpxb3iT4tp/ZCVEwSnEsLxx0bqyhLpdfOpc6fn7OR8+UClSV5n9E6aSS8MPtnRfp32bAb0nmbRn6H8ndwLUQ==", s


def test_kauf_stop_loss_und_pruefrunde():
    con, cfg = frische_welt()
    jetzt = T0
    verlauf(con, "btc_usdc", 100.0, 103.0, jetzt)        # klarer Aufwärtstrend
    assert schritt(con, cfg, {"btc_usdc": 103.0}, jetzt, NIX) == "gekauft"
    assert abs(konto.equity(con, {"btc_usdc": 103.0}) - 700.0) < 1.0

    # Kurs bricht ein -> Stop-Loss -> Verlust -> Sperre
    jetzt += 600
    schritt(con, cfg, {"btc_usdc": 98.0}, jetzt, NIX)
    assert "btc_usdc" not in konto.positionen(con)
    assert konto.get(con, "pruefung_offen") == 1
    assert konto.get(con, "verlustserie") == 1

    # Während der Abkühlzeit kein Neueinstieg, auch wenn das Signal wieder da wäre
    verlauf(con, "btc_usdc", 100.0, 104.0, jetzt)
    assert schritt(con, cfg, {"btc_usdc": 104.0}, jetzt + 60, NIX).startswith("gesperrt")

    # Nach der Abkühlzeit: Prüfrunde ruft den Sammler auf und gibt frei
    aufrufe = []
    erg = schritt(con, cfg, {"btc_usdc": 104.0}, jetzt + 1000, lambda c: aufrufe.append(1))
    assert aufrufe == [1]
    assert konto.get(con, "pruefung_offen") == 0
    assert erg in ("gekauft", "kein Signal")


def test_pruefrunde_blockt_bei_schlechten_signalen():
    con, cfg = frische_welt()
    assert pruefrunde(con, cfg, NIX, T0) == (True, [])
    db.messwert_speichern(con, "fear_greed", 10.0, "t", zeit=T0 - 30)  # Panik
    frei, gruende = pruefrunde(con, cfg, NIX, T0)
    assert not frei and any("Panik" in g for g in gruende)
    db.messwert_speichern(con, "fear_greed", 50.0, "t", zeit=T0 - 10)
    db.ereignis_speichern(con, schluessel="x", quelle="t", kategorie="news",
                          titel="Exchange hacked", relevanz=5, richtung="negativ", erfasst_zeit=T0 - 600)
    frei, gruende = pruefrunde(con, cfg, NIX, T0)
    assert not frei and any("hacked" in g for g in gruende)
    con2, cfg2 = frische_welt()                                     # Sammler weg -> keine Freigabe

    def kaputt(c):
        raise OSError("kein Internet")
    frei, gruende = pruefrunde(con2, cfg2, kaputt, T0)
    assert not frei and "Sammler nicht erreichbar" in gruende[0]


def test_veraltete_daten_geben_nicht_frei():
    """Internet weg, Sammler läuft 'durch' ohne Fehler: alte Werte dürfen nicht freigeben."""
    con, cfg = frische_welt()
    frei, gruende = pruefrunde(con, cfg, NIX, T0 + 3 * 3600)
    assert not frei and any("veraltet" in g for g in gruende)
    verlauf(con, "btc_usdc", 100.0, 103.0, T0 + 3 * 3600)        # Kaufsignal, aber Beobachter stumm
    assert schritt(con, cfg, {"btc_usdc": 103.0}, T0 + 3 * 3600, NIX).startswith("gesperrt: Beobachter")


def test_pruefrunde_laesst_sich_nicht_aussitzen():
    """Nach 6 Fehlversuchen: Pause bis morgen, aber die Prüfrunde bleibt offen."""
    con, cfg = frische_welt()
    konto.setze(con, "pruefung_offen", 1)
    konto.setze(con, "pruefung_naechste", T0)
    jetzt = T0
    for i in range(cfg.pruefung_max_fehlschlaege):
        db.messwert_speichern(con, "fear_greed", 5.0, "t", zeit=jetzt)       # Panik hält an
        db.messwert_speichern(con, "marktkap_aenderung_24h_pct", 0.0, "t", zeit=jetzt)
        db.messwert_speichern(con, "kraken_stoerung", 0.0, "t", zeit=jetzt)
        assert schritt(con, cfg, {"btc_usdc": 100.0}, jetzt, NIX).startswith("gesperrt")
        jetzt += cfg.pruefung_wiederholung_s
    morgen = (T0 // 86400 + 1) * 86400
    assert konto.get(con, "pruefung_offen") == 1 and konto.get(con, "pruefung_naechste") == morgen
    for name, w in [("fear_greed", 5.0), ("marktkap_aenderung_24h_pct", 0.0), ("kraken_stoerung", 0.0)]:
        db.messwert_speichern(con, name, w, "t", zeit=morgen + 60)
    assert schritt(con, cfg, {"btc_usdc": 100.0}, morgen + 60, NIX) == "gesperrt: Prüfrunde offen"


def test_grenzen_folgen_dem_usdc_budget():
    cfg = Config()
    assert cfg.startkapital == 430.0 and abs(cfg.todesgrenze - 322.5) < 1e-9 and abs(cfg.vorwarnung - 365.5) < 1e-9
    assert all(p.endswith("USDC") for p in cfg.paare.values())


def test_todesgrenze_ist_endgueltig():
    with tempfile.TemporaryDirectory() as d:
        lock = Path(d) / "TOT.lock"
        con, cfg = frische_welt()
        cfg.lockdatei = lock
        konto.kaufen(con, cfg, "btc_usdc", 100.0, 175.0, T0 - 3600)
        konto.setze(con, "cash", 420.0)                      # 420 + 175*0.99 < 600 -> unter der Grenze
        assert schritt(con, cfg, {"btc_usdc": 99.0}, T0, NIX) == "tot"
        assert not konto.positionen(con)                      # alles zu USDC
        assert lock.exists() and "gestorben" in lock.read_text(encoding="utf-8")
        assert konto.get(con, "tot") == 1
        # Auch bei traumhaftem Signal nie wieder aktiv
        verlauf(con, "btc_usdc", 100.0, 110.0, T0 + 600)
        assert schritt(con, cfg, {"btc_usdc": 110.0}, T0 + 600, NIX) == "tot"
        assert not konto.positionen(con)


def test_vorwarnstufe():
    con, cfg = frische_welt()
    konto.setze(con, "cash", 630.0)                           # zwischen 600 und 640
    verlauf(con, "btc_usdc", 100.0, 103.0, T0)
    assert schritt(con, cfg, {"btc_usdc": 103.0}, T0, NIX).startswith("gesperrt: Vorwarnstufe")
    assert not konto.positionen(con)


def test_tageslimit():
    con, cfg = frische_welt()
    schritt(con, cfg, {"btc_usdc": 100.0}, T0, NIX)            # setzt Tagesstart (700)
    konto.setze(con, "cash", 650.0)                           # -7 % am Tag, aber über Todesgrenze
    assert schritt(con, cfg, {"btc_usdc": 100.0}, T0 + 60, NIX) == "gesperrt: Tageslimit erreicht"


def test_tausch_nur_aus_dem_plus_und_in_staerkeren_coin():
    con, cfg = frische_welt()
    # btc: seit Stunden fallend (Trend negativ) und aktuell klar über dem Einstand -> darf getauscht werden
    verlauf(con, "btc_usdc", 110.0, 101.0, T0)
    verlauf(con, "eth_usdc", 100.0, 103.0, T0)                 # eth: starker Aufwärtstrend
    konto.kaufen(con, cfg, "btc_usdc", 100.0, 175.0, T0 - 3600)
    vorher = konto.equity(con, {"btc_usdc": 102.0, "eth_usdc": 103.0})
    erg = schritt(con, cfg, {"btc_usdc": 102.0, "eth_usdc": 103.0}, T0, NIX)
    assert erg == "getauscht", erg
    pos = konto.positionen(con)
    assert "btc_usdc" not in pos and "eth_usdc" in pos
    nachher = konto.equity(con, {"btc_usdc": 102.0, "eth_usdc": 103.0})
    assert 0 < vorher - nachher < 175 * 0.01                  # nur Gebühren (2 x 0,4 %) gingen verloren
    assert konto.get(con, "pruefung_offen", 0) == 0           # aus dem Plus -> keine Prüfrunde

    # Im Minus wird NICHT getauscht (das regelt der Stop-Loss samt Prüfrunde)
    con2, cfg2 = frische_welt()
    verlauf(con2, "btc_usdc", 110.0, 99.0, T0)
    verlauf(con2, "eth_usdc", 100.0, 103.0, T0)
    konto.kaufen(con2, cfg2, "btc_usdc", 100.0, 175.0, T0 - 3600)
    assert schritt(con2, cfg2, {"btc_usdc": 99.5, "eth_usdc": 103.0}, T0, NIX) != "getauscht"


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f()
            print("ok", n)
