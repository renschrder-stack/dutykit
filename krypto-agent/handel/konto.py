"""Virtuelles Konto (Simulation) + Zustand des Bots, alles in der SQLite-Datei."""
import time

SCHEMA = """
CREATE TABLE IF NOT EXISTS zustand (k TEXT PRIMARY KEY, v TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS positionen (
    name TEXT PRIMARY KEY, menge REAL, einstieg REAL, kosten REAL,
    stop REAL, ziel REAL, zeit INTEGER);
CREATE TABLE IF NOT EXISTS trades (
    id INTEGER PRIMARY KEY AUTOINCREMENT, zeit INTEGER, name TEXT, seite TEXT,
    menge REAL, preis REAL, gebuehr REAL, pnl REAL, grund TEXT);
"""


def init(con, cfg):
    con.executescript(SCHEMA)
    if get(con, "cash") is None:
        setze(con, "cash", cfg.startkapital_eur)


def get(con, k, standard=None):
    r = con.execute("SELECT v FROM zustand WHERE k=?", (k,)).fetchone()
    return float(r["v"]) if r else standard


def setze(con, k, v):
    con.execute("INSERT INTO zustand (k,v) VALUES (?,?) "
                "ON CONFLICT(k) DO UPDATE SET v=excluded.v", (k, str(v)))
    con.commit()


def positionen(con):
    return {r["name"]: dict(r) for r in con.execute("SELECT * FROM positionen")}


def equity(con, preise):
    summe = get(con, "cash", 0.0)
    for name, p in positionen(con).items():
        summe += p["menge"] * preise.get(name, p["einstieg"])
    return summe


def kaufen(con, cfg, name, preis, eur, jetzt):
    """Kauft für `eur` (inkl. Gebühr). Gibt die Menge zurück."""
    menge = (eur / (1 + cfg.gebuehr)) / preis
    kosten = menge * preis * (1 + cfg.gebuehr)
    setze(con, "cash", get(con, "cash") - kosten)
    con.execute("INSERT OR REPLACE INTO positionen VALUES (?,?,?,?,?,?,?)",
                (name, menge, preis, kosten, preis * (1 - cfg.stop_loss),
                 preis * (1 + cfg.take_profit), jetzt))
    con.execute("INSERT INTO trades (zeit,name,seite,menge,preis,gebuehr,pnl,grund) "
                "VALUES (?,?,?,?,?,?,NULL,?)",
                (jetzt, name, "kauf", menge, preis, kosten - menge * preis, "signal"))
    con.commit()
    return menge


def verkaufen(con, cfg, name, preis, grund, jetzt):
    """Verkauft die ganze Position, gibt den Gewinn/Verlust (netto, nach Gebühren) zurück."""
    p = positionen(con)[name]
    erloes = p["menge"] * preis * (1 - cfg.gebuehr)
    pnl = erloes - p["kosten"]
    setze(con, "cash", get(con, "cash") + erloes)
    con.execute("DELETE FROM positionen WHERE name=?", (name,))
    con.execute("INSERT INTO trades (zeit,name,seite,menge,preis,gebuehr,pnl,grund) "
                "VALUES (?,?,?,?,?,?,?,?)",
                (jetzt, name, "verkauf", p["menge"], preis,
                 p["menge"] * preis * cfg.gebuehr, pnl, grund))
    con.commit()
    return pnl


def trades_heute(con, jetzt):
    tag0 = jetzt - jetzt % 86400
    return con.execute("SELECT COUNT(*) c FROM trades WHERE zeit>=?", (tag0,)).fetchone()["c"]
