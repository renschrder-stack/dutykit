"""Historische Kurse laden (15-Minuten-Kerzen) und als CSV in daten/historie/ ablegen.

Quelle: öffentliche Binance-Marktdaten (kein Key nötig), Paare gegen USDT.
Annahme: USDT ~ USDC ~ 1 Dollar. Kraken-Kurse weichen davon nur minimal ab,
Kraken selbst liefert per API aber nur die letzten 720 Kerzen.

    python -m backtest.daten          # lädt bzw. ergänzt BTC, ETH, SOL
"""
import csv
import json
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ORDNER = Path(__file__).resolve().parent.parent / "daten" / "historie"
URL = "https://data-api.binance.vision/api/v3/klines?symbol={s}&interval=15m&limit=1000&startTime={t}"
SYMBOLE = {"btc": "BTCUSDT", "eth": "ETHUSDT", "sol": "SOLUSDT"}
START = 1577836800  # 2020-01-01
SCHRITT = 900


def laden(coin, ordner=ORDNER):
    """Gibt Liste von (zeit, open, high, low, close) zurück, aufsteigend."""
    datei = Path(ordner) / f"{coin}_15m.csv"
    if not datei.exists():
        return []
    with open(datei, newline="") as f:
        return [(int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4])) for r in csv.reader(f)]


def _block(coin, t):
    req = urllib.request.Request(URL.format(s=SYMBOLE[coin], t=t * 1000),
                                 headers={"User-Agent": "krypto-agent/0.1"})
    for versuch in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode())
        except OSError:
            time.sleep(2 * (versuch + 1))
    raise OSError(f"Kursdaten für {coin} ab {t} nicht ladbar")


def aktualisieren(coin, ordner=ORDNER, bis=None):
    """Lädt fehlende Kerzen nach (mehrere Anfragen gleichzeitig). Gibt die Zahl neuer Kerzen zurück."""
    Path(ordner).mkdir(parents=True, exist_ok=True)
    datei = Path(ordner) / f"{coin}_15m.csv"
    alt = laden(coin, ordner)
    t0 = (alt[-1][0] + SCHRITT) if alt else START
    bis = bis or int(time.time()) - SCHRITT
    starts = list(range(t0, bis, 1000 * SCHRITT))
    with ThreadPoolExecutor(8) as pool:
        bloecke = list(pool.map(lambda t: _block(coin, t), starts))
    jetzt, neu = time.time(), {}
    for b in bloecke:
        for z in b:
            if z[6] / 1000 < jetzt and z[0] // 1000 >= t0:      # nur abgeschlossene, neue Kerzen
                neu[z[0] // 1000] = z
    with open(datei, "a", newline="") as f:
        w = csv.writer(f)
        for t in sorted(neu):
            w.writerow([t, *neu[t][1:5]])
    return len(neu)


if __name__ == "__main__":
    for c in SYMBOLE:
        print(c, "neu:", aktualisieren(c), "gesamt:", len(laden(c)))
