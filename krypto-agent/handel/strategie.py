"""Einfache Trendregel: kurzer Durchschnitt klar über dem langen und Kurs darüber."""


def _mittel(con, name, von, bis):
    r = con.execute("SELECT AVG(wert) m, COUNT(*) n, MIN(zeit) z0 FROM messwerte "
                    "WHERE name=? AND zeit>=? AND zeit<=?", (name, von, bis)).fetchone()
    return r["m"], r["n"], r["z0"]


def signal_kaufen(con, cfg, name, preis, jetzt):
    lang, n_lang, z0 = _mittel(con, name, jetzt - cfg.lang_s, jetzt)
    if lang is None or n_lang < 8 or z0 is None or jetzt - z0 < cfg.lang_s * 0.85:
        return False  # zu wenig Verlauf (Aufwärmphase ~4 h)
    kurz, n_kurz, _ = _mittel(con, name, jetzt - cfg.kurz_s, jetzt)
    if kurz is None or n_kurz < 3:
        return False
    return kurz > lang * (1 + cfg.trend_schwelle) and preis > kurz
