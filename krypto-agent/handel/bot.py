"""Trade-Bot. Start:
    python -m handel.bot --einmal            # ein Schritt (Simulation)
    python -m handel.bot                     # Endlosschleife alle 5 Minuten (Simulation)
    python -m handel.bot --modus validieren  # Simulation + Orders bei Kraken nur prüfen lassen
Echtes Handeln ist absichtlich noch NICHT eingebaut (erst nach der Simulationsphase).
"""
import argparse
import sys
import time
from pathlib import Path

from sammler import db, wissen
from sammler.run import durchlauf as sammler_durchlauf

from . import kraken, konto
from .config import Config
from .pruefung import pruefrunde
from .strategie import signal_kaufen, trend


def _log(msg, jetzt):
    print(f"[{time.strftime('%H:%M:%S', time.gmtime(jetzt))}] {msg}")


def _sterben(con, cfg, preise, jetzt, eq, privat=None):
    """Todesgrenze erreicht: alles zu USDC, Bot stirbt endgültig (Sperrdatei + Datenbank)."""
    for name in list(konto.positionen(con)):
        _verkaufen(con, cfg, name, preise[name], "todesgrenze", jetzt, privat)
    konto.setze(con, "tot", 1)
    if cfg.lockdatei:
        Path(cfg.lockdatei).parent.mkdir(parents=True, exist_ok=True)
        Path(cfg.lockdatei).write_text(
            f"Bot gestorben am {time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(jetzt))} UTC "
            f"bei {eq:.2f} USDC (Todesgrenze {cfg.todesgrenze:.0f} USDC).\n"
            "Alle Positionen wurden zu USDC verkauft. Der Bot startet nicht mehr.\n"
            "Nur du kannst ihn bewusst neu starten: diese Datei UND den Datenbankeintrag "
            "'tot' loeschen, am besten mit neuer Konfiguration.\n", encoding="utf-8")
    _log(f"TODESGRENZE: {eq:.2f} USDC <= {cfg.todesgrenze:.0f} USDC. Alles verkauft. Bot ist tot.", jetzt)


def _tausch_suchen(con, cfg, preise, jetzt):
    """Findet (von, nach): schwacher Trend bei `von`, klares Kaufsignal bei `nach`,
    und der Tausch passiert nur aus dem Plus heraus (kein Verlust -> keine Prüfrunde nötig)."""
    pos = konto.positionen(con)
    for b, pb in preise.items():
        if b in pos or not signal_kaufen(con, cfg, b, pb, jetzt):
            continue
        sb = trend(con, cfg, b, jetzt)[0]
        for a, p in pos.items():
            ta = trend(con, cfg, a, jetzt)
            if ta is None or ta[0] >= 0 or sb - ta[0] < cfg.rotation_vorsprung:
                continue
            beine = 1 if ((a, b) in cfg.direkte_tausch_paare or (b, a) in cfg.direkte_tausch_paare) else 2
            if konto.tausch_pnl(cfg, p, preise[a], beine) >= 0:
                return a, b, beine
    return None


def _verlust_registrieren(con, cfg, jetzt):
    serie = konto.get(con, "verlustserie", 0) + 1
    konto.setze(con, "verlustserie", serie)
    warte = cfg.abkuehlung_s if serie == 1 else cfg.abkuehlung_serie_s
    konto.setze(con, "pruefung_offen", 1)
    konto.setze(con, "pruefung_naechste", jetzt + warte)
    konto.setze(con, "pruefung_fehl", 0)
    _log(f"Verlust -> Neueinstiege gesperrt, Prüfrunde in {warte // 60} min (Verlustserie {int(serie)})", jetzt)


def _verkaufen(con, cfg, name, preis, grund, jetzt, privat=None):
    if privat:
        _validieren(privat, cfg, name, "sell", konto.positionen(con)[name]["menge"])
    pnl = konto.verkaufen(con, cfg, name, preis, grund, jetzt)
    _log(f"VERKAUF {name} @ {preis:.2f} ({grund}) Ergebnis {pnl:+.2f} USDC", jetzt)
    if pnl < 0:
        _verlust_registrieren(con, cfg, jetzt)
    else:
        konto.setze(con, "verlustserie", 0)
    return pnl


def _validieren(privat, cfg, name, seite, menge, stop=None):
    try:
        privat.order_pruefen(cfg.paare[name], seite, menge, stop)
        print(f"   Kraken-Prüfung ok ({seite} {name})")
    except Exception as e:
        print(f"   Kraken-Prüfung FEHLER ({seite} {name}): {e}")


def schritt(con, cfg, preise, jetzt, sammler_lauf=sammler_durchlauf, privat=None):
    """Ein Entscheidungsschritt. `preise`: {name: kurs}."""
    for name, preis in preise.items():                       # Verlauf für die Strategie
        con.execute("INSERT INTO messwerte (name,wert,zeit,quelle) VALUES (?,?,?,?)",
                    (name, preis, jetzt, "bot"))
    con.commit()
    eq = konto.equity(con, preise)

    # --- Tageswechsel ---
    tag = jetzt // 86400
    if konto.get(con, "tag") != tag:
        konto.setze(con, "tag", tag)
        konto.setze(con, "tagesstart_equity", eq)

    # --- Todesgrenze (hart, endgültig) ---
    if konto.get(con, "tot", 0) == 1:
        return "tot"
    if eq <= cfg.todesgrenze:
        _sterben(con, cfg, preise, jetzt, eq, privat)
        return "tot"

    # --- Offene Positionen: Stop-Loss / Take-Profit ---
    for name, p in konto.positionen(con).items():
        kurs = preise[name]
        if kurs <= p["stop"]:
            _verkaufen(con, cfg, name, kurs, "stop-loss", jetzt, privat)
        elif kurs >= p["ziel"]:
            _verkaufen(con, cfg, name, kurs, "take-profit", jetzt, privat)

    # --- Prüfrunde nach Verlust (Kontakt zum Sammler) ---
    if konto.get(con, "pruefung_offen", 0) == 1 and jetzt >= konto.get(con, "pruefung_naechste", 0):
        frei, gruende = pruefrunde(con, cfg, sammler_lauf, jetzt)
        if frei:
            konto.setze(con, "pruefung_offen", 0)
            _log("Prüfrunde bestanden -> Neueinstiege wieder erlaubt", jetzt)
        else:
            fehl = konto.get(con, "pruefung_fehl", 0) + 1
            konto.setze(con, "pruefung_fehl", fehl)
            _log(f"Prüfrunde NICHT bestanden ({int(fehl)}/{cfg.pruefung_max_fehlschlaege}): "
                 + "; ".join(gruende), jetzt)
            if fehl >= cfg.pruefung_max_fehlschlaege:
                konto.setze(con, "pruefung_naechste", (jetzt // 86400 + 1) * 86400)
                konto.setze(con, "pruefung_fehl", 0)
                _log("Zu oft durchgefallen -> Pause bis morgen (UTC), dann neue Prüfrunde", jetzt)
            else:
                konto.setze(con, "pruefung_naechste", jetzt + cfg.pruefung_wiederholung_s)

    # --- Darf neu eingestiegen werden? ---
    eq = konto.equity(con, preise)
    start = konto.get(con, "tagesstart_equity", eq)
    if konto.get(con, "pruefung_offen", 0) == 1:
        return "gesperrt: Prüfrunde offen"
    if jetzt < konto.get(con, "pause_bis", 0):
        return "gesperrt: Pause bis morgen"
    if start > 0 and (eq - start) / start <= -cfg.tageslimit:
        return "gesperrt: Tageslimit erreicht"
    if konto.trades_heute(con, jetzt) >= cfg.max_trades_pro_tag:
        return "gesperrt: Trade-Limit des Tages"
    if eq <= cfg.vorwarnung:
        return f"gesperrt: Vorwarnstufe ({eq:.0f} USDC, Todesgrenze {cfg.todesgrenze:.0f})"
    sperre, grund = wissen.risikofenster(con, jetzt=jetzt, max_alter_s=cfg.daten_max_alter_s)
    if sperre:
        return f"gesperrt: {grund}"

    # --- Tausch: schwachen Coin direkt in einen stärkeren wechseln ---
    tausch = _tausch_suchen(con, cfg, preise, jetzt)
    if tausch:
        a, b, beine = tausch
        if privat:
            menge_a = konto.positionen(con)[a]["menge"]
            _validieren(privat, cfg, a, "sell", menge_a)
            _validieren(privat, cfg, b, "buy", menge_a * preise[a] * (1 - cfg.gebuehr * beine) / preise[b])
        pnl = konto.tauschen(con, cfg, a, b, preise[a], preise[b], jetzt, beine)
        _log(f"TAUSCH {a} -> {b} ({beine} Gebühr(en), Ergebnis {pnl:+.2f} USDC)", jetzt)
        return "getauscht"
    if len(konto.positionen(con)) >= cfg.max_offene_positionen:
        return "voll"

    # --- Signal ---
    for name, preis in preise.items():
        if name in konto.positionen(con):
            continue
        if signal_kaufen(con, cfg, name, preis, jetzt):
            betrag = min(eq * cfg.max_position_anteil, konto.get(con, "cash"))
            if betrag < 5.0:
                return "zu wenig Geld"
            menge = (betrag / (1 + cfg.gebuehr)) / preis
            if privat:
                _validieren(privat, cfg, name, "buy", menge, preis * (1 - cfg.stop_loss))
            konto.kaufen(con, cfg, name, preis, betrag, jetzt)
            _log(f"KAUF {name} @ {preis:.2f} für {betrag:.2f} USDC (Stop {preis*(1-cfg.stop_loss):.2f})", jetzt)
            return "gekauft"
    return "kein Signal"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--einmal", action="store_true")
    p.add_argument("--minuten", type=int, default=5)
    p.add_argument("--modus", choices=["simuliert", "validieren"], default="simuliert")
    a = p.parse_args()
    cfg = Config()
    if cfg.lockdatei and Path(cfg.lockdatei).exists():
        print(Path(cfg.lockdatei).read_text(encoding="utf-8"))
        sys.exit(1)
    con = db.verbinden()
    konto.init(con, cfg)
    privat = kraken.Privat() if a.modus == "validieren" else None
    while True:
        jetzt = int(time.time())
        try:
            roh = kraken.ticker(list(cfg.paare.values()))
            preise = {n: roh[k] for n, k in cfg.paare.items()}
            ergebnis = schritt(con, cfg, preise, jetzt, privat=privat)
            eq = konto.equity(con, preise)
            _log(f"Kapital {eq:.2f} USDC | {ergebnis}", jetzt)
            if ergebnis == "tot":
                print("Der Bot ist gestorben und beendet sich. Siehe daten/TOT.lock.")
                break
        except Exception as e:
            _log(f"Fehler im Schritt (nichts getan): {e}", jetzt)
        if a.einmal:
            break
        time.sleep(a.minuten * 60)


if __name__ == "__main__":
    main()
