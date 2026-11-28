# Krypto-Agent – Teil 1: Sammler

Sammelt Infos (Termine, News, Marktdaten, Kraken-Status) und legt sie in
`daten/wissen.db` (SQLite) ab. Der Trade-Bot liest nur über `sammler/wissen.py`.
Nur Python-Standardbibliothek (3.10+), keine Installation, keine API-Keys.

## Start (Windows/Mac/Linux)
    cd krypto-agent
    python -m sammler.run --einmal     # ein Durchlauf zum Testen
    python -m sammler.run              # läuft dauerhaft, alle 15 Minuten
    python tests/test_sammler.py       # Tests

## Quellen
- `daten/termine.json`: Fed- und EZB-Termine (von Hand pflegen, offizielle Seiten prüfen!)
- RSS: CoinDesk, Cointelegraph, Fed-Pressemitteilungen, EZB-Presse
- Fear & Greed (alternative.me), CoinGecko global, Kraken-Preise, Kraken-Statusseite

## Für den Trade-Bot (`from sammler import db, wissen`)
- `wissen.risikofenster(con)` -> (True, Grund): keine neuen Positionen eröffnen
- `wissen.anstehend(con, stunden=48)` -> kommende Termine
- `wissen.kuerzlich(con, stunden=6)` -> neue relevante Meldungen
- `wissen.letzter_wert(con, "fear_greed")` -> aktuellster Messwert

Die Bewertung (Relevanz 1-5, Richtung) ist regelbasiert (`bewertung.py`) und nur eine
grobe Einschätzung. Gerüchte tragen Konfidenz "niedrig"/"mittel", offizielle Quellen "hoch".

# Teil 2: Trade-Bot (nur Simulation)
    python -m handel.bot --einmal            # ein Schritt
    python -m handel.bot                     # läuft dauerhaft, alle 5 Minuten
    python -m handel.bot --modus validieren  # zusätzlich Orders bei Kraken nur PRÜFEN lassen
    python tests/test_handel.py              # Tests
Virtuelles Konto mit 700 EUR, Spot, ohne Hebel. Echtes Handeln ist noch nicht eingebaut.
Der Sammler muss parallel laufen (`python -m sammler.run`). Die Strategie braucht ca. 4 h Aufwärmzeit.

Schutzschichten (alle in `handel/config.py` einstellbar): Stop-Loss 3 %, Take-Profit 6 %, max. 25 %
pro Position, Tageslimit -5 %, max. 6 Trades/Tag, Risikofenster (Termine/Hacks/Störung),
Vorwarnstufe bei 640 EUR (keine neuen Käufe) und **Todesgrenze bei 600 EUR**.

**Todesgrenze:** Erreicht das verwaltete Vermögen 600 EUR, verkauft der Bot alles zu EUR, schreibt
`daten/TOT.lock`, setzt `tot=1` in der Datenbank und beendet sich. Solange die Sperrdatei existiert,
startet er nicht mehr. Nur du kannst ihn bewusst neu starten (Datei und DB-Eintrag löschen). Der Bot erzeugt
nie selbst einen Nachfolger. Grenze wird alle 5 Minuten geprüft; bei einem plötzlichen Crash kann der Kurs
dazwischen darunter fallen.

**Tausch:** Der Bot wechselt einen Coin mit schwachem Trend direkt in einen Coin mit Kaufsignal (Trend mind.
1 %-Punkt besser), aber nur aus dem Plus heraus, damit ein Tausch nie einen Verlust realisiert. Kosten:
2 Gebühren, oder 1 Gebühr bei Paaren in `direkte_tausch_paare` (leer, bis per Validierung bestätigt).

**Regel "Prüfrunde nach Verlust"** (`handel/pruefung.py`): Nach einem Verlust sind Neueinstiege gesperrt
(15 min, bei Verlust in Folge 60 min). Danach ruft der Bot den Sammler sofort auf und prüft: Risikofenster,
Fear&Greed <= 20, Gesamtmarkt 24h <= -5 %, negative Meldungen ab Relevanz 4. Erst wenn alles ruhig ist,
wird freigegeben; sonst Wiederholung alle 30 min, nach 6 Fehlversuchen Pause bis zum nächsten Tag.
Sammler nicht erreichbar = keine Freigabe.
