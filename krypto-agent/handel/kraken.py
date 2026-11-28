"""Minimaler Kraken-REST-Client (nur Standardbibliothek)."""
import base64
import hashlib
import hmac
import json
import os
import time
import urllib.parse
import urllib.request
from pathlib import Path

ENV_DATEI = Path(__file__).resolve().parent.parent / ".env"


def env_laden(datei=ENV_DATEI):
    """Liest KEY=WERT-Zeilen aus krypto-agent/.env (nicht in Git). Gesetzte Variablen gewinnen."""
    if not Path(datei).exists():
        return
    for zeile in Path(datei).read_text(encoding="utf-8-sig").splitlines():
        if "=" in zeile and not zeile.strip().startswith("#"):
            k, v = zeile.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"\''))


BASIS = "https://api.kraken.com"


def signatur(secret_b64, pfad, nonce, postdaten):
    """API-Sign laut Kraken-Doku: HMAC-SHA512(uri + SHA256(nonce + post)), Key base64."""
    sha = hashlib.sha256((str(nonce) + postdaten).encode()).digest()
    mac = hmac.new(base64.b64decode(secret_b64), pfad.encode() + sha, hashlib.sha512)
    return base64.b64encode(mac.digest()).decode()


def _anfrage(url, daten=None, header=None, timeout=20):
    body = urllib.parse.urlencode(daten).encode() if daten is not None else None
    req = urllib.request.Request(url, data=body, headers=header or {})
    req.add_header("User-Agent", "krypto-agent/0.1")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def ticker(paare):
    """Gibt {paar: letzter_preis} zurück. Pro Paar eine Anfrage, damit die Zuordnung sicher ist."""
    erg = {}
    for paar in paare:
        antwort = _anfrage(f"{BASIS}/0/public/Ticker?pair={paar}")
        if antwort.get("error"):
            raise RuntimeError(antwort["error"])
        erg[paar] = float(next(iter(antwort["result"].values()))["c"][0])
    return erg


class Privat:
    """Zugriff mit API-Key: Bestand lesen und Orders prüfen lassen."""

    def __init__(self, key=None, secret=None):
        env_laden()
        self.key = key or os.environ.get("KRAKEN_KEY", "")
        self.secret = secret or os.environ.get("KRAKEN_SECRET", "")
        if not (self.key and self.secret):
            raise RuntimeError("KRAKEN_KEY / KRAKEN_SECRET nicht gesetzt")

    def _post(self, pfad, daten):
        daten = dict(daten, nonce=int(time.time() * 1000))
        post = urllib.parse.urlencode(daten)
        header = {"API-Key": self.key,
                  "API-Sign": signatur(self.secret, pfad, daten["nonce"], post),
                  "Content-Type": "application/x-www-form-urlencoded"}
        antwort = _anfrage(BASIS + pfad, daten, header)
        if antwort.get("error"):
            raise RuntimeError(antwort["error"])
        return antwort["result"]

    def guthaben(self):
        return self._post("/0/private/Balance", {})

    def order_pruefen(self, paar, seite, menge, stop_loss_preis=None):
        """Lässt Kraken eine Market-Order NUR PRÜFEN (validate=true). Führt nie etwas aus.
        Eine Funktion für echte Orders gibt es absichtlich noch nicht."""
        d = {"pair": paar, "type": seite, "ordertype": "market",
             "volume": f"{menge:.8f}", "validate": "true"}
        if stop_loss_preis:
            d["close[ordertype]"] = "stop-loss"
            d["close[price]"] = f"{stop_loss_preis:.2f}"
        return self._post("/0/private/AddOrder", d)


if __name__ == "__main__":          # python -m handel.kraken  -> Key testen, Bestand zeigen
    for name, menge in sorted(Privat().guthaben().items()):
        if float(menge) > 0:
            print(f"{name:10s} {float(menge):.8f}")
