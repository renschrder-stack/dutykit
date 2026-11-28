"""Regel: Nach einem Verlust gibt es eine Prüfrunde mit dem Sammler.

1. Neueinstiege sind gesperrt, bis die Abkühlzeit vorbei ist.
2. Der Bot ruft den Sammler SOFORT auf (frische Daten).
3. Er prüft die Marktsignale. Nur wenn alles unauffällig ist, wird entsperrt.
Keine frischen Daten (Sammler/Internet weg, Werte zu alt) = keine Freigabe.
"""
from sammler import wissen


def pruefrunde(con, cfg, sammler_lauf, jetzt=None):
    """Gibt (frei, gruende) zurück."""
    gruende = []
    try:
        sammler_lauf(con)
    except Exception as e:
        gruende.append(f"Sammler nicht erreichbar: {e}")

    alter = cfg.daten_max_alter_s
    sperre, grund = wissen.risikofenster(con, jetzt=jetzt, max_alter_s=alter)
    if sperre:
        gruende.append(grund)

    fg = wissen.letzter_wert(con, "fear_greed", alter, jetzt)
    if fg is None:
        gruende.append("Fear&Greed fehlt oder ist veraltet")
    elif fg <= cfg.fg_min:
        gruende.append(f"Panik im Markt (Fear&Greed {fg:.0f})")

    mk = wissen.letzter_wert(con, "marktkap_aenderung_24h_pct", alter, jetzt)
    if mk is None:
        gruende.append("Gesamtmarkt-Wert fehlt oder ist veraltet")
    elif mk <= cfg.markt_24h_min:
        gruende.append(f"Gesamtmarkt 24h {mk:.1f} %")

    for r in wissen.kuerzlich(con, 6, cfg.neg_relevanz_min, jetzt):
        if r["richtung"] == "negativ":
            gruende.append(f"Negative Meldung: {r['titel'][:80]}")
            break

    return (len(gruende) == 0), gruende
