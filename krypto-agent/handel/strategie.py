"""Langsame Trend-Regel. Käufer und Backtest benutzen genau diese beiden Funktionen."""


def mittel(schlusskurse, tage):
    """Durchschnitt der letzten `tage` Schlusskurse; None, wenn zu wenige da sind."""
    if len(schlusskurse) < tage:
        return None
    return sum(schlusskurse[-tage:]) / tage


def regime(kurs, m, band, drin):
    """Soll der Coin gehalten werden? Zwischen den beiden Schwellen bleibt alles, wie es ist."""
    if m is None:
        return drin
    if kurs > m * (1 + band):
        return True
    if kurs < m * (1 - band):
        return False
    return drin
