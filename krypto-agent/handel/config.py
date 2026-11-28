from dataclasses import dataclass, field
from pathlib import Path

LOCKDATEI = Path(__file__).resolve().parent.parent / "daten" / "TOT.lock"


@dataclass
class Config:
    # Der Käufer arbeitet NUR mit USDC. Alle Beträge und Grenzen sind in USDC.
    startkapital: float = 430.0            # USDC-Budget des Käufers
    gebuehr: float = 0.004                 # 0,4 % pro Order (Kraken Taker, vorsichtig)
    # Coins: Name in der Datenbank -> Kraken-Paar
    paare: dict = field(default_factory=lambda: {"btc_usdc": "XBTUSDC", "eth_usdc": "ETHUSDC"})
    # Langsame Trend-Regel: Standard ist USDC. Ein Coin wird nur gehalten, solange sein
    # Tagesschlusskurs über dem Durchschnitt der letzten `trend_tage` Tage liegt.
    trend_tage: int = 100
    band: float = 0.02                     # rein erst 2 % über, raus erst 2 % unter dem Durchschnitt
    coin_anteil: float = 0.5               # höchstens die Hälfte des Budgets in Coins (gleich verteilt)
    # Schutzschichten
    todes_verlust: float = 0.25            # HARTE GRENZE: 25 % des Budgets weg -> alles zu USDC, Bot stirbt
    vorwarn_verlust: float = 0.15          # 15 % weg: keine neuen Käufe mehr
    daten_max_alter_s: int = 3600          # Beobachter-Daten älter als 1 h = keine Käufe, keine Freigabe
    lockdatei: object = LOCKDATEI          # existiert sie, startet der Bot nicht mehr
    tageslimit: float = 0.05               # -5 % am Tag -> Pause bis morgen
    max_trades_pro_tag: int = 6
    # Regel "Prüfrunde nach Verlust"
    abkuehlung_s: int = 900                # nach 1. Verlust 15 min warten
    abkuehlung_serie_s: int = 3600         # nach weiteren Verlusten in Folge 60 min
    pruefung_wiederholung_s: int = 1800    # fällt die Prüfung durch: alle 30 min neu
    pruefung_max_fehlschlaege: int = 6     # danach Pause bis zum nächsten Tag
    fg_min: float = 20.0                   # Fear&Greed <= 20 = Panik -> nicht kaufen
    markt_24h_min: float = -5.0            # Gesamtmarkt 24h <= -5 % -> nicht kaufen
    neg_relevanz_min: int = 4              # negative Meldung ab Relevanz 4 sperrt

    @property
    def todesgrenze(self):
        return self.startkapital * (1 - self.todes_verlust)

    @property
    def vorwarnung(self):
        return self.startkapital * (1 - self.vorwarn_verlust)
