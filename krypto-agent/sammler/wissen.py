"""Leseschnittstelle für den Trade-Bot. Der Bot importiert nur dieses Modul."""
import time

from . import db


def anstehend(con, stunden=48, min_relevanz=3):
    """Termine, die in den nächsten `stunden` stattfinden."""
    jetzt = int(time.time())
    return con.execute(
        """SELECT * FROM ereignisse
           WHERE ereignis_zeit BETWEEN ? AND ? AND relevanz >= ?
             AND kategorie = 'termin'
           ORDER BY ereignis_zeit""",
        (jetzt, jetzt + stunden * 3600, min_relevanz)).fetchall()


def kuerzlich(con, stunden=6, min_relevanz=3):
    """Neu erfasste Meldungen der letzten `stunden`."""
    seit = int(time.time()) - stunden * 3600
    return con.execute(
        """SELECT * FROM ereignisse
           WHERE erfasst_zeit >= ? AND relevanz >= ? AND kategorie != 'termin'
           ORDER BY relevanz DESC, erfasst_zeit DESC""",
        (seit, min_relevanz)).fetchall()


def letzter_wert(con, name):
    r = con.execute("SELECT wert FROM messwerte WHERE name=? ORDER BY zeit DESC LIMIT 1",
                    (name,)).fetchone()
    return r["wert"] if r else None


def risikofenster(con, vor_stunden=24, nach_stunden=4):
    """True + Grund, wenn der Bot keine neuen Positionen eröffnen sollte.

    Gründe: wichtiger Termin steht kurz bevor / lief gerade, Kraken-Störung,
    oder eine Relevanz-5-Meldung der letzten Stunden (z. B. Hack).
    """
    jetzt = int(time.time())
    t = con.execute(
        """SELECT titel FROM ereignisse WHERE kategorie='termin' AND relevanz>=5
           AND ereignis_zeit BETWEEN ? AND ? LIMIT 1""",
        (jetzt - nach_stunden * 3600, jetzt + vor_stunden * 3600)).fetchone()
    if t:
        return True, f"Termin: {t['titel']}"
    if letzter_wert(con, "kraken_stoerung") == 1:
        return True, "Kraken meldet eine Störung"
    h = con.execute(
        """SELECT titel FROM ereignisse WHERE kategorie!='termin' AND relevanz>=5
           AND erfasst_zeit >= ? LIMIT 1""", (jetzt - 3 * 3600,)).fetchone()
    if h:
        return True, f"Kritische Meldung: {h['titel']}"
    return False, ""
