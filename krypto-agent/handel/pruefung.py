"""Regel: Nach einem Verlust gibt es eine Prüfrunde mit dem Sammler.

1. Neueinstiege sind gesperrt, bis die Abkühlzeit vorbei ist.
2. Der Bot ruft den Sammler SOFORT auf (frische Daten).
3. Er prüft die Marktsignale. Nur wenn alles unauffällig ist, wird entsperrt.
Keine Daten (Sammler/Internet weg) = keine Freigabe.
"""
from sammler import wissen


def pruefrunde(con, cfg, sammler_lauf):
    """Gibt (frei, gruende) zurück."""
    gruende = []
    try:
        sammler_lauf(con)
    except Exception as e:
        gruende.append(f"Sammler nicht erreichbar: {e}")

    sperre, grund = wissen.risikofenster(con)
    if sperre:
        gruende.append(grund)

    fg = wissen.letzter_wert(con, "fear_greed")
    if fg is None:
        gruende.append("Fear&Greed unbekannt")
    elif fg <= cfg.fg_min:
        gruende.append(f"Panik im Markt (Fear&Greed {fg:.0f})")

    mk = wissen.letzter_wert(con, "marktkap_aenderung_24h_pct")
    if mk is not None and mk <= cfg.markt_24h_min:
        gruende.append(f"Gesamtmarkt 24h {mk:.1f} %")

    for r in wissen.kuerzlich(con, 6, cfg.neg_relevanz_min):
        if r["richtung"] == "negativ":
            gruende.append(f"Negative Meldung: {r['titel'][:80]}")
            break

    return (len(gruende) == 0), gruende
