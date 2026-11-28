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
Virtuelles Konto mit **430 USDC**, Spot, ohne Hebel. Der Käufer arbeitet nur mit USDC und handelt nur
BTC/USDC und ETH/USDC. Alle Grenzen leiten sich vom USDC-Budget ab. Echtes Handeln ist nicht eingebaut.

**Langsame Trend-Regel** (`handel/strategie.py`, dieselbe Funktion wie im Backtest): Standard ist USDC.
Ein Coin wird nur gehalten, solange sein Tagesschlusskurs über dem Durchschnitt der letzten 100 Tage liegt
(rein erst 2 % darüber, raus erst 2 % darunter). Entschieden wird einmal pro Tag nach dem Tagesschluss (UTC).
Höchstens die Hälfte des Budgets steckt in Coins (je Coin ein Viertel). Es gibt keinen Stop-Loss und kein
Take-Profit mehr: der Ausstieg ist der Trendbruch, dazu die Todesgrenze.

Der Sammler (Beobachter) muss parallel laufen (`python -m sammler.run`); er liefert auch die Tageskurse.
Fehlen frische Daten (Messwerte älter als 1 h, Tageskurs von gestern fehlt), kauft der Bot nicht.
Verkäufe sind immer erlaubt.

**Kraken-Key** (nur Leserechte, nie Auszahlen): Datei `krypto-agent/.env` mit `KRAKEN_KEY=...` und
`KRAKEN_SECRET=...` (bei Kraken "Private key"). Die Datei ist von Git ausgeschlossen.
Test: `python -m handel.kraken` zeigt den Bestand.

Schutzschichten (alle in `handel/config.py` einstellbar): max. 50 % in Coins, Tageslimit -5 %,
max. 6 Trades/Tag, Risikofenster (Termine/Hacks/Störung/veraltete Daten), Prüfrunde nach Verlust,
Vorwarnstufe bei -15 % (365,50 USDC, keine neuen Käufe) und **Todesgrenze bei -25 % (322,50 USDC)**.

**Todesgrenze:** Erreicht das Budget die Grenze, verkauft der Bot alles zu USDC, schreibt
`daten/TOT.lock`, setzt `tot=1` in der Datenbank und beendet sich. Solange die Sperrdatei existiert,
startet er nicht mehr. Nur du kannst ihn bewusst neu starten (Datei und DB-Eintrag löschen). Der Bot erzeugt
nie selbst einen Nachfolger. Grenze wird alle 5 Minuten geprüft; bei einem plötzlichen Crash kann der Kurs
dazwischen darunter fallen.

**Regel "Prüfrunde nach Verlust"** (`handel/pruefung.py`): Nach einem Verlust sind Neueinstiege gesperrt
(mindestens 15 min, bei Verlust in Folge 60 min). Danach ruft der Bot den Sammler sofort auf und prüft: Risikofenster,
Fear&Greed <= 20, Gesamtmarkt 24h <= -5 %, negative Meldungen ab Relevanz 4. Erst wenn alles ruhig ist,
wird freigegeben; sonst Wiederholung alle 30 min, nach 6 Fehlversuchen Pause bis zum nächsten Tag und dann
eine neue Prüfrunde (kein automatisches Freigeben). Fehlende oder veraltete Daten = keine Freigabe.

# Teil 3: Backtest (Regeln an alten Kursen prüfen)
    python -m backtest.daten         # 15-Minuten-Kurse BTC/ETH/SOL seit 2020 laden (einmalig ca. 10 min)
    python -m backtest.run           # Bericht: Regeln gegen "USDC liegen lassen" und "ETH halten"
    python tests/test_backtest.py    # Tests
Rechnet mit Gebühr, Kursrutsch und 6 % Zins auf ruhendes USDC. Signal aus dem Schlusskurs, Handel erst
zur nächsten Eröffnung (kein Blick in die Zukunft). Teil 3 des Berichts wählt die Einstellung jedes Jahr
nur aus den Jahren davor - das ist die ehrlichste Zahl. Nachrichten und Termine lassen sich nicht
rücktesten. Kurse stammen von Binance gegen USDT (praktisch gleich USDC); liegen in `daten/historie/`
und sind nicht in Git.
