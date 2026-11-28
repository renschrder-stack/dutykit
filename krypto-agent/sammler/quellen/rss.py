"""RSS/Atom-News (Krypto, Fed, EZB)."""
import hashlib
import xml.etree.ElementTree as ET
from calendar import timegm
from email.utils import parsedate_to_datetime
from datetime import datetime

from .. import db
from ..bewertung import bewerten
from ..http import holen

FEEDS = {
    "coindesk": "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "cointelegraph": "https://cointelegraph.com/rss",
    "fed_presse": "https://www.federalreserve.gov/feeds/press_all.xml",
    "ezb_presse": "https://www.ecb.europa.eu/rss/press.html",
}
# Offizielle Zentralbankquellen sind verlässlicher als Nachrichtenportale
HOHE_KONFIDENZ = {"fed_presse", "ezb_presse"}


def _zeit(text):
    if not text:
        return None
    try:
        return int(parsedate_to_datetime(text).timestamp())
    except (TypeError, ValueError):
        pass
    try:
        return timegm(datetime.fromisoformat(text.replace("Z", "+00:00")).utctimetuple())
    except ValueError:
        return None


def parsen(xml_bytes):
    """Gibt Liste von (titel, text, link, zeit) zurück (RSS 2.0 und Atom)."""
    wurzel = ET.fromstring(xml_bytes)
    eintraege = []
    for it in wurzel.iter():
        tag = it.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        def feld(*namen):
            for k in it:
                if k.tag.split("}")[-1] in namen:
                    return (k.text or "").strip(), k
            return "", None
        titel, _ = feld("title")
        text, _ = feld("description", "summary", "content")
        link, lk = feld("link")
        if not link and lk is not None:
            link = lk.attrib.get("href", "")
        zeit, _ = feld("pubDate", "published", "updated", "date")
        if titel:
            eintraege.append((titel, text, link, _zeit(zeit)))
    return eintraege


def sammeln(con, feeds=None, lader=holen):
    neu = 0
    for name, url in (feeds or FEEDS).items():
        try:
            eintraege = parsen(lader(url))
        except Exception as e:  # eine kaputte Quelle darf den Rest nicht stoppen
            print(f"[rss] {name}: {e}")
            continue
        for titel, text, link, zeit in eintraege[:40]:
            rel, richtung, konf = bewerten(titel, text)
            if name in HOHE_KONFIDENZ:
                konf = "hoch"
                rel = max(rel, 3)
            schluessel = "rss:" + hashlib.sha1((link or titel).encode()).hexdigest()
            if db.ereignis_speichern(
                con, schluessel=schluessel, quelle=name, kategorie="news",
                titel=titel, text=text, url=link, ereignis_zeit=zeit,
                relevanz=rel, richtung=richtung, konfidenz=konf):
                neu += 1
    return neu
