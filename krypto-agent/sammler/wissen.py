"""Leseschnittstelle für den Käufer. Der Bot importiert nur dieses Modul.

Alle Funktionen nehmen optional `jetzt` (Unix-Zeit), damit Tests und Backtests
mit einer anderen Uhr laufen können. Meldungen zählen nach ihrem
Veröffentlichungszeitpunkt (falls bekannt), nicht nach dem Einsammeln.
"""
import time

ZEIT = "COALESCE(ereignis_zeit, erfasst_zeit)"


def anstehend(con, stunden=48, min_relevanz=3, jetzt=None):
    """Termine, die in den nächsten `stunden` stattfinden."""
    jetzt = int(jetzt or time.time())
    return con.execute(
        """SELECT * FROM ereignisse
           WHERE ereignis_zeit BETWEEN ? AND ? AND relevanz >= ?
             AND kategorie = 'termin'
           ORDER BY ereignis_zeit""",
        (jetzt, jetzt + stunden * 3600, min_relevanz)).fetchall()


def kuerzlich(con, stunden=6, min_relevanz=3, jetzt=None):
    """Meldungen der letzten `stunden`."""
    jetzt = int(jetzt or time.time())
    return con.execute(
        f"""SELECT * FROM ereignisse
           WHERE {ZEIT} BETWEEN ? AND ? AND relevanz >= ? AND kategorie != 'termin'
           ORDER BY relevanz DESC, {ZEIT} DESC""",
        (jetzt - stunden * 3600, jetzt + 3600, min_relevanz)).fetchall()


def tagesschluss(con, name, anzahl, jetzt=None):
    """Die letzten `anzahl` abgeschlossenen Tage als [(tag, schlusskurs)], älteste zuerst."""
    jetzt = int(jetzt or time.time())
    r = con.execute("SELECT tag, schluss FROM tageskurse WHERE name=? AND tag<? ORDER BY tag DESC LIMIT ?",
                    (name, jetzt - jetzt % 86400, anzahl)).fetchall()
    return [(x["tag"], x["schluss"]) for x in reversed(r)]


def letzter_wert(con, name, max_alter_s=None, jetzt=None):
    """Aktuellster Messwert. Mit `max_alter_s`: None, wenn der Wert älter ist."""
    jetzt = int(jetzt or time.time())
    r = con.execute("SELECT wert, zeit FROM messwerte WHERE name=? AND zeit<=? "
                    "ORDER BY zeit DESC LIMIT 1", (name, jetzt)).fetchone()
    if not r or (max_alter_s is not None and jetzt - r["zeit"] > max_alter_s):
        return None
    return r["wert"]


def risikofenster(con, vor_stunden=24, nach_stunden=4, jetzt=None, max_alter_s=3600):
    """True + Grund, wenn der Bot keine neuen Positionen eröffnen sollte.

    Gründe: wichtiger Termin steht kurz bevor / lief gerade, Kraken-Störung,
    eine Relevanz-5-Meldung der letzten Stunden (z. B. Hack) - oder der
    Beobachter liefert keine frischen Daten (dann wird nicht blind gekauft).
    """
    jetzt = int(jetzt or time.time())
    t = con.execute(
        """SELECT titel FROM ereignisse WHERE kategorie='termin' AND relevanz>=5
           AND ereignis_zeit BETWEEN ? AND ? LIMIT 1""",
        (jetzt - nach_stunden * 3600, jetzt + vor_stunden * 3600)).fetchone()
    if t:
        return True, f"Termin: {t['titel']}"
    stoerung = letzter_wert(con, "kraken_stoerung", max_alter_s, jetzt)
    if stoerung is None:
        return True, "Beobachter-Daten fehlen oder sind veraltet"
    if stoerung == 1:
        return True, "Kraken meldet eine Störung"
    h = con.execute(
        f"""SELECT titel FROM ereignisse WHERE kategorie!='termin' AND relevanz>=5
           AND {ZEIT} BETWEEN ? AND ? LIMIT 1""", (jetzt - 3 * 3600, jetzt + 3600)).fetchone()
    if h:
        return True, f"Kritische Meldung: {h['titel']}"
    return False, ""
