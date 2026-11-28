from dataclasses import dataclass, field


@dataclass
class Config:
    startkapital_eur: float = 20.0
    gebuehr: float = 0.004                 # 0,4 % pro Order (Kraken Taker, vorsichtig)
    # Coins: Name in der Datenbank -> Kraken-Paar
    paare: dict = field(default_factory=lambda: {
        "btc_eur": "XBTEUR", "eth_eur": "ETHEUR", "sol_eur": "SOLEUR"})
    # Positionsgröße und Ausstieg
    max_position_anteil: float = 0.30      # max. 30 % des Kapitals pro Position
    stop_loss: float = 0.03                # -3 % -> verkaufen
    take_profit: float = 0.06              # +6 % -> verkaufen
    max_offene_positionen: int = 2
    # Schutzschichten
    tageslimit: float = 0.10               # -10 % am Tag -> Pause bis morgen
    not_aus_eur: float = 12.0              # darunter: alles verkaufen und stoppen
    max_trades_pro_tag: int = 6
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
