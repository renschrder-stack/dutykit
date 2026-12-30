"""Vorlagen-Linter: Pflichtfelder, Platzhalter, Quellen, Prüfstand. Exit-Code 1 bei Fehlern.

Aufruf:  python scripts/vorlagen_pruefen.py
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

DATEI = Path(__file__).parent.parent / "vorlagen.json"
ENTWUERFE = DATEI.with_name("entwuerfe.json")
FELDER = {"id", "land", "sprache", "titel", "anliegen", "fuer_wen", "nicht_fuer", "form", "frist", "versand", "mensch_noetig",
          "vorher_klaeren", "felder", "text", "quellen", "pruefstand", "geprueft"}


def pruefen(vorlagen: list[dict] | None = None) -> list[str]:
    if vorlagen is None:
        live = json.loads(DATEI.read_text(encoding="utf-8"))["vorlagen"]
        vorlagen = live + json.loads(ENTWUERFE.read_text(encoding="utf-8"))["entwuerfe"]
    fehler, ids = [], set()
    for v in vorlagen:
        n = v.get("id", "?")
        if leer := sorted(k for k in FELDER if not v.get(k)):
            fehler.append(f"{n}: Felder fehlen oder sind leer: {leer}")
            continue
        if n in ids:
            fehler.append(f"{n}: doppelte ID")
        ids.add(n)
        if v["land"] not in {"DE", "LU"} or not n.startswith(v["land"].lower() + "-"):
            fehler.append(f"{n}: Land und ID passen nicht zusammen")
        im_text, erklaert = set(re.findall(r"\{(\w+)\}", v["text"])), {f["name"] for f in v["felder"]}
        if im_text != erklaert:
            fehler.append(f"{n}: Platzhalter und Felder verschieden: {sorted(im_text ^ erklaert)}")
        for q in v["quellen"]:
            if not q.get("url", "").startswith("https://") or not q.get("fundstelle") or not q.get("stuetzt"):
                fehler.append(f"{n}: Quelle braucht url, fundstelle und stuetzt")
            if v["pruefstand"] == "belegt" and not re.fullmatch(r"[0-9a-f]{64}", q.get("sha256", "")):
                fehler.append(f"{n}: belegt nur mit Prüfsumme des abgerufenen Wortlauts je Quelle")
        if v["pruefstand"] not in {"belegt", "zu_pruefen", "abgelehnt", "inhaber", "gesperrt"}:
            fehler.append(f"{n}: unbekannter Prüfstand")
        if v["pruefstand"] == "zu_pruefen" and not v.get("anmerkung"):
            fehler.append(f"{n}: 'zu_pruefen' braucht eine Anmerkung")
        try:
            date.fromisoformat(v["geprueft"])
        except ValueError:
            fehler.append(f"{n}: geprueft ist kein ISO-Datum")
    return fehler


if __name__ == "__main__":
    f = pruefen()
    print("\n".join("FEHLER " + x for x in f) or "Vorlagen in Ordnung")
    sys.exit(bool(f))
