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
