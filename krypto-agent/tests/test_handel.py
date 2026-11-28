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


def tage(con, name, kurse, jetzt):
    """Tagesschlusskurse eintragen; der letzte Wert ist der gestrige Tag."""
    heute = jetzt - jetzt % 86400
    for i, w in enumerate(kurse):
        con.execute("INSERT OR REPLACE INTO tageskurse VALUES (?,?,?)",
                    (name, heute - (len(kurse) - i) * 86400, w))
    con.commit()


def frisch(con, jetzt):
    for name, w in [("fear_greed", 50.0), ("marktkap_aenderung_24h_pct", 0.5), ("kraken_stoerung", 0.0)]:
        db.messwert_speichern(con, name, w, "test", zeit=jetzt - 60)


AUF = [100.0] * 99 + [110.0]      # gestern klar über dem 100-Tage-Mittel -> halten
AB = [100.0] * 99 + [90.0]        # gestern klar darunter -> raus
MITTE = [100.0] * 99 + [101.0]    # innerhalb des Bandes -> nichts ändern


def test_signatur_beispiel_aus_kraken_doku():
    sec = "kQH5HW/8p1uGOVjbgWA7FunAmGO8lsSUXNsu3eow76sz84Q18fWxnyRzBHCd3pd5nE9qa99HAZtuZuj6F1huXg=="
    post = "nonce=1616492376594&ordertype=limit&pair=XBTUSD&price=37500&type=buy&volume=1.25"
    s = kraken.signatur(sec, "/0/private/AddOrder", 1616492376594, post)
    assert s == "4/dpxb3iT4tp/ZCVEwSnEsLxx0bqyhLpdfOpc6fn7OR8+UClSV5n9E6aSS8MPtnRfp32bAb0nmbRn6H8ndwLUQ==", s


def test_trend_kauf_groesse_und_obergrenze():
    con, cfg = frische_welt()
    tage(con, "btc_usdc", AUF, T0)
    tage(con, "eth_usdc", AUF, T0)
    P = {"btc_usdc": 110.0, "eth_usdc": 110.0}
    assert schritt(con, cfg, P, T0, NIX) == "gekauft"
    assert schritt(con, cfg, P, T0 + 300, NIX) == "gekauft"
    pos = konto.positionen(con)
    assert set(pos) == {"btc_usdc", "eth_usdc"}
    assert all(abs(p["kosten"] - 175.0) < 1.5 for p in pos.values())        # je ein Viertel von 700
    assert konto.get(con, "cash") >= 349.0                                  # mindestens die Hälfte bleibt USDC
    assert schritt(con, cfg, P, T0 + 600, NIX).startswith("hält")           # kein Nachkaufen


def test_band_aendert_nichts_und_ohne_trend_bleibt_usdc():
    con, cfg = frische_welt()
    tage(con, "btc_usdc", MITTE, T0)
    tage(con, "eth_usdc", AB, T0)
    assert schritt(con, cfg, {"btc_usdc": 101.0, "eth_usdc": 90.0}, T0, NIX) == "kein Trend, bleibt in USDC"
    assert not konto.positionen(con) and konto.get(con, "cash") == 700.0


def test_trend_bruch_verkauft_und_pruefrunde():
    con, cfg = frische_welt()
    tage(con, "btc_usdc", AUF, T0)
    tage(con, "eth_usdc", AB, T0)
    assert schritt(con, cfg, {"btc_usdc": 110.0, "eth_usdc": 90.0}, T0, NIX) == "gekauft"

    # Nächster Tag: BTC schließt unter dem Mittel -> Verkauf mit Verlust -> Sperre
    morgen = T0 + 86400
    tage(con, "btc_usdc", AUF + [90.0], morgen)
    tage(con, "eth_usdc", AB + [90.0], morgen)
    frisch(con, morgen)
    schritt(con, cfg, {"btc_usdc": 90.0, "eth_usdc": 90.0}, morgen, NIX)
    assert not konto.positionen(con)
    assert konto.get(con, "pruefung_offen") == 1 and konto.get(con, "verlustserie") == 1

    # Übermorgen wieder Aufwärtstrend, aber die Abkühlzeit... ist vorbei -> Prüfrunde ruft den Sammler
    spaeter = morgen + 86400
    tage(con, "btc_usdc", AUF + [90.0, 115.0], spaeter)
    tage(con, "eth_usdc", AB + [90.0, 90.0], spaeter)
    frisch(con, spaeter)
    aufrufe = []
    erg = schritt(con, cfg, {"btc_usdc": 115.0, "eth_usdc": 90.0}, spaeter, lambda c: aufrufe.append(1))
    assert aufrufe == [1] and konto.get(con, "pruefung_offen") == 0 and erg == "gekauft"


def test_sperre_waehrend_abkuehlzeit():
    con, cfg = frische_welt()
    tage(con, "btc_usdc", AUF, T0)
    tage(con, "eth_usdc", AB, T0)
    konto.setze(con, "pruefung_offen", 1)
    konto.setze(con, "pruefung_naechste", T0 + 900)
    assert schritt(con, cfg, {"btc_usdc": 110.0, "eth_usdc": 90.0}, T0, NIX) == "gesperrt: Prüfrunde offen"


def test_veraltete_tageskurse_kein_kauf():
    con, cfg = frische_welt()
    tage(con, "btc_usdc", AUF, T0 - 3 * 86400)                              # letzter Kurs 4 Tage alt
    tage(con, "eth_usdc", AUF, T0 - 3 * 86400)
    konto.setze(con, "soll_btc_usdc", 1)                                    # alter Kaufwunsch
    erg = schritt(con, cfg, {"btc_usdc": 110.0, "eth_usdc": 110.0}, T0, NIX)
    assert erg.startswith("gesperrt: Tageskurse") and not konto.positionen(con)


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
    tage(con, "btc_usdc", AUF, T0)                               # Kaufsignal, aber Beobachter stumm
    tage(con, "eth_usdc", AUF, T0)
    P = {"btc_usdc": 110.0, "eth_usdc": 110.0}
    assert schritt(con, cfg, P, T0 + 3 * 3600, NIX).startswith("gesperrt: Beobachter")


def test_pruefrunde_laesst_sich_nicht_aussitzen():
    """Nach 6 Fehlversuchen: Pause bis morgen, aber die Prüfrunde bleibt offen."""
    con, cfg = frische_welt()
    P = {"btc_usdc": 110.0, "eth_usdc": 110.0}
    tage(con, "btc_usdc", AUF, T0)
    tage(con, "eth_usdc", AUF, T0)
    konto.setze(con, "pruefung_offen", 1)
    konto.setze(con, "pruefung_naechste", T0)
    jetzt = T0
    for i in range(cfg.pruefung_max_fehlschlaege):
        db.messwert_speichern(con, "fear_greed", 5.0, "t", zeit=jetzt)       # Panik hält an
        db.messwert_speichern(con, "marktkap_aenderung_24h_pct", 0.0, "t", zeit=jetzt)
        db.messwert_speichern(con, "kraken_stoerung", 0.0, "t", zeit=jetzt)
        assert schritt(con, cfg, P, jetzt, NIX).startswith("gesperrt")
        jetzt += cfg.pruefung_wiederholung_s
    morgen = (T0 // 86400 + 1) * 86400
    tage(con, "btc_usdc", AUF + [110.0], morgen + 60)
    tage(con, "eth_usdc", AUF + [110.0], morgen + 60)
    assert konto.get(con, "pruefung_offen") == 1 and konto.get(con, "pruefung_naechste") == morgen
    for name, w in [("fear_greed", 5.0), ("marktkap_aenderung_24h_pct", 0.0), ("kraken_stoerung", 0.0)]:
        db.messwert_speichern(con, name, w, "t", zeit=morgen + 60)
    assert schritt(con, cfg, P, morgen + 60, NIX) == "gesperrt: Prüfrunde offen"


def test_grenzen_folgen_dem_usdc_budget():
    cfg = Config()
    assert cfg.startkapital == 430.0 and abs(cfg.todesgrenze - 322.5) < 1e-9 and abs(cfg.vorwarnung - 365.5) < 1e-9
    assert cfg.coin_anteil == 0.5 and set(cfg.paare) == {"btc_usdc", "eth_usdc"}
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
        tage(con, "btc_usdc", AUF, T0)
        assert schritt(con, cfg, {"btc_usdc": 110.0}, T0 + 600, NIX) == "tot"
        assert not konto.positionen(con)


def test_vorwarnstufe():
    con, cfg = frische_welt()
    konto.setze(con, "cash", 630.0)                           # zwischen 600 und 640
    tage(con, "btc_usdc", AUF, T0)
    tage(con, "eth_usdc", AUF, T0)
    assert schritt(con, cfg, {"btc_usdc": 110.0, "eth_usdc": 110.0}, T0, NIX).startswith("gesperrt: Vorwarnstufe")
    assert not konto.positionen(con)


def test_tageslimit():
    con, cfg = frische_welt()
    P = {"btc_usdc": 110.0, "eth_usdc": 110.0}
    schritt(con, cfg, P, T0, NIX)                             # setzt Tagesstart (700), noch kein Trend
    tage(con, "btc_usdc", AUF, T0)
    tage(con, "eth_usdc", AUF, T0)
    konto.setze(con, "trend_tag_btc_usdc", 0)                 # Trend neu entscheiden lassen
    konto.setze(con, "cash", 650.0)                           # -7 % am Tag, aber über Todesgrenze
    assert schritt(con, cfg, P, T0 + 60, NIX) == "gesperrt: Tageslimit erreicht"


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f()
            print("ok", n)
