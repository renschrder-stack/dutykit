"""Kleiner HTTP-Helfer (nur Standardbibliothek)."""
import json
import urllib.request

USER_AGENT = "krypto-agent-sammler/0.1"


def holen(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def json_holen(url, timeout=20):
    return json.loads(holen(url, timeout).decode("utf-8"))
