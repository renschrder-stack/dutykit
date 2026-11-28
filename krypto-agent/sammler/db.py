"""Wissensdatenbank (SQLite). Der Sammler schreibt, der Trade-Bot liest."""
import sqlite3
import time
from pathlib import Path

DB_STANDARD = Path(__file__).resolve().parent.parent / "daten" / "wissen.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS ereignisse (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    schluessel    TEXT UNIQUE NOT NULL,   -- verhindert Duplikate
    quelle        TEXT NOT NULL,
    kategorie     TEXT NOT NULL,          -- termin | news | status | makro
    titel         TEXT NOT NULL,
    text          TEXT DEFAULT '',
    url           TEXT DEFAULT '',
    ereignis_zeit INTEGER,                -- Unix-Zeit; bei Terminen in der Zukunft
    erfasst_zeit  INTEGER NOT NULL,
    relevanz      INTEGER NOT NULL DEFAULT 1,   -- 1 (egal) .. 5 (sehr wichtig)
    richtung      TEXT NOT NULL DEFAULT 'unklar', -- positiv | negativ | unklar
    konfidenz     TEXT NOT NULL DEFAULT 'mittel' -- niedrig | mittel | hoch
);
CREATE INDEX IF NOT EXISTS idx_ereignis_zeit ON ereignisse(ereignis_zeit);
CREATE INDEX IF NOT EXISTS idx_erfasst ON ereignisse(erfasst_zeit);

CREATE TABLE IF NOT EXISTS messwerte (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    name    TEXT NOT NULL,                -- z. B. fear_greed, btc_dominanz
    wert    REAL NOT NULL,
    zeit    INTEGER NOT NULL,
    quelle  TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_mess ON messwerte(name, zeit);

CREATE TABLE IF NOT EXISTS tageskurse (       -- abgeschlossene Tage (UTC) für die Trend-Regel
    name    TEXT NOT NULL,                -- z. B. btc_usdc
    tag     INTEGER NOT NULL,             -- Unix-Zeit des Tagesbeginns
    schluss REAL NOT NULL,
    PRIMARY KEY (name, tag)
);
"""


def verbinden(pfad=None):
    pfad = Path(pfad) if pfad else DB_STANDARD
    if str(pfad) != ":memory:":
        pfad.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(pfad), timeout=30)
    con.row_factory = sqlite3.Row
    if str(pfad) != ":memory:":
        con.execute("PRAGMA journal_mode=WAL")   # Beobachter und Käufer schreiben gleichzeitig
    con.executescript(SCHEMA)
    return con


def ereignis_speichern(con, *, schluessel, quelle, kategorie, titel, text="",
                       url="", ereignis_zeit=None, relevanz=1,
                       richtung="unklar", konfidenz="mittel", erfasst_zeit=None):
    """Gibt True zurück, wenn neu angelegt (False = gab es schon)."""
    cur = con.execute(
        """INSERT OR IGNORE INTO ereignisse
           (schluessel, quelle, kategorie, titel, text, url, ereignis_zeit,
            erfasst_zeit, relevanz, richtung, konfidenz)
           VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
        (schluessel, quelle, kategorie, titel, text[:2000], url, ereignis_zeit,
         int(erfasst_zeit or time.time()), relevanz, richtung, konfidenz),
    )
    con.commit()
    return cur.rowcount == 1


def messwert_speichern(con, name, wert, quelle, zeit=None):
    con.execute(
        "INSERT INTO messwerte (name, wert, zeit, quelle) VALUES (?,?,?,?)",
        (name, float(wert), int(zeit or time.time()), quelle),
    )
    con.commit()
