"""Feste Termine (Fed, EZB) aus daten/termine.json."""
import json
from datetime import datetime, timezone
from pathlib import Path

from .. import db

DATEI = Path(__file__).resolve().parent.parent.parent / "daten" / "termine.json"

# (Schlüssel in der JSON, Titel, Stunde UTC, Minute UTC, Quelle-URL)
ARTEN = {
    "fed_fomc_entscheidung": ("US-Zinsentscheidung (Fed/FOMC)", 19, 0,  # 14:00 ET ~ 19:00 UTC
                              "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"),
    "ezb_zinsentscheidung": ("EZB-Zinsentscheidung", 13, 15,
                             "https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html"),
}


def sammeln(con, datei=None):
    daten = json.loads(Path(datei or DATEI).read_text(encoding="utf-8"))
    neu, zukunft = 0, 0
    jetzt = datetime.now(timezone.utc)
    for art, (titel, std, minute, url) in ARTEN.items():
        for tag in daten.get(art, []):
            d = datetime.strptime(tag, "%Y-%m-%d").replace(
                hour=std, minute=minute, tzinfo=timezone.utc)
            zukunft += d > jetzt
            if db.ereignis_speichern(
                con, schluessel=f"termin:{art}:{tag}", quelle="termine.json",
                kategorie="termin", titel=titel, url=url,
                ereignis_zeit=int(d.timestamp()), relevanz=5,
                konfidenz="hoch",
                text="Marktbewegende Zentralbank-Entscheidung. Rund um den Termin sind starke Schwankungen üblich."):
                neu += 1
    if not zukunft:
        print("[termine] WARNUNG: kein künftiger Termin in termine.json - bitte nachtragen!")
    return neu
