from dataclasses import dataclass, field
from pathlib import Path

LOCKDATEI = Path(__file__).resolve().parent.parent / "daten" / "TOT.lock"


@dataclass
class Config:
    # Der Käufer arbeitet NUR mit USDC. Alle Beträge und Grenzen sind in USDC.
    startkapital: float = 430.0            # USDC-Budget des Käufers
    gebuehr: float = 0.004                 # 0,4 % pro Order (Kraken Taker, vorsichtig)
    # Coins: Name in der Datenbank -> Kraken-Paar
    paare: dict = field(default_factory=lambda: {
        "btc_usdc": "XBTUSDC", "eth_usdc": "ETHUSDC", "sol_usdc": "SOLUSDC"})
    # Direkte Kraken-Tauschpaare (1 Gebühr statt 2). Standard leer = vorsichtig mit 2 Gebühren.
    direkte_tausch_paare: frozenset = frozenset()
    # Positionsgröße und Ausstieg
    max_position_anteil: float = 0.25      # max. 25 % des Kapitals pro Position
    stop_loss: float = 0.03                # -3 % -> verkaufen
    take_profit: float = 0.06              # +6 % -> verkaufen
    max_offene_positionen: int = 2
    # Schutzschichten
    todes_verlust: float = 0.25            # HARTE GRENZE: 25 % des Budgets weg -> alles zu USDC, Bot stirbt
    vorwarn_verlust: float = 0.15          # 15 % weg: keine neuen Käufe mehr
    daten_max_alter_s: int = 3600          # Beobachter-Daten älter als 1 h = keine Käufe, keine Freigabe
    lockdatei: object = LOCKDATEI          # existiert sie, startet der Bot nicht mehr
    tageslimit: float = 0.05               # -5 % am Tag -> Pause bis morgen
    max_trades_pro_tag: int = 6
    # Tausch (Rotation): nur aus dem Plus heraus, wenn ein anderer Coin klar stärker ist
    rotation_vorsprung: float = 0.01       # Trend des Ziels muss >= 1 %-Punkt besser sein
    # Regel "Prüfrunde nach Verlust"
    abkuehlung_s: int = 900                # nach 1. Verlust 15 min warten
    abkuehlung_serie_s: int = 3600         # nach weiteren Verlusten in Folge 60 min
    pruefung_wiederholung_s: int = 1800    # fällt die Prüfung durch: alle 30 min neu
    pruefung_max_fehlschlaege: int = 6     # danach Pause bis zum nächsten Tag
    fg_min: float = 20.0                   # Fear&Greed <= 20 = Panik -> nicht kaufen
    markt_24h_min: float = -5.0            # Gesamtmarkt 24h <= -5 % -> nicht kaufen
    neg_relevanz_min: int = 4              # negative Meldung ab Relevanz 4 sperrt
    # Strategie (Trend): Mittel der letzten 1 h über Mittel der letzten 4 h
    kurz_s: int = 3600
    lang_s: int = 4 * 3600
    trend_schwelle: float = 0.002          # +0,2 %

    @property
    def todesgrenze(self):
        return self.startkapital * (1 - self.todes_verlust)

    @property
    def vorwarnung(self):
        return self.startkapital * (1 - self.vorwarn_verlust)
