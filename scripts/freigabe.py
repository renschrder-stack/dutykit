"""Freigabe von Vorlagen. Einziger Weg von entwuerfe.json nach vorlagen.json.

  python scripts/freigabe.py liste
  python scripts/freigabe.py freigeben ID         nur der Prüfer; ruft jede Quelle im Wortlaut ab, sonst keine Freigabe
  python scripts/freigabe.py ablehnen ID GRUND    nur der Prüfer; nach der zweiten Ablehnung entscheidet der Inhaber
  python scripts/freigabe.py sperren ID GRUND     nimmt eine veröffentlichte Vorlage sofort zurück
  python scripts/freigabe.py abgleich             sperrt Vorlagen, deren Gesetzestext sich geändert hat
  python scripts/freigabe.py testfall ID          nur der Bau-Agent; merkt einen Entwurf als Prüfung des Prüfers vor
"""
import hashlib
import json
import sys
from datetime import date
from pathlib import Path

import quellen_pruefen

WURZEL = Path(__file__).parent.parent
ENTWUERFE = WURZEL / "entwuerfe.json"
VORLAGEN = WURZEL / "vorlagen.json"
TESTFAELLE = WURZEL / "betrieb" / "testfaelle.json"
STOPP = WURZEL / "betrieb" / "FREIGABE-STOPP.md"
FEHLERBUCH = WURZEL / "betrieb" / "FEHLERBUCH.md"


def lies(pfad: Path) -> dict:
    return json.loads(pfad.read_text(encoding="utf-8"))


def _schreib(pfad: Path, daten) -> None:
    pfad.write_text(json.dumps(daten, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _finde(liste: list[dict], vid: str) -> dict:
    for v in liste:
        if v["id"] == vid:
            return v
    raise SystemExit(f"{vid} nicht gefunden")


def _buch(vid: str, text: str) -> None:
    with FEHLERBUCH.open("a", encoding="utf-8") as f:
        f.write(f"- {date.today().isoformat()} · {vid} · {text}\n")


def _kennung(v: dict) -> str:
    return hashlib.sha256(f"{v['id']}|{v['form']}|{v['frist']}|{v['text']}".encode()).hexdigest()


def _ist_testfall(v: dict) -> bool:
    return TESTFAELLE.exists() and _kennung(v) in lies(TESTFAELLE)


def testfall(vid: str) -> None:
    alt = lies(TESTFAELLE) if TESTFAELLE.exists() else []
    _schreib(TESTFAELLE, alt + [_kennung(_finde(lies(ENTWUERFE)["entwuerfe"], vid))])


def freigeben(vid: str, summe=quellen_pruefen.pruefsumme) -> tuple[bool, str]:
    if STOPP.exists():
        return False, "Freigabe gestoppt, siehe betrieb/FREIGABE-STOPP.md. Aufheben kann nur der Inhaber."
    daten = lies(ENTWUERFE)
    v = _finde(daten["entwuerfe"], vid)
    if v["pruefstand"] != "zu_pruefen":
        return False, f"Prüfstand ist {v['pruefstand']}, freigegeben wird nur zu_pruefen"
    if _ist_testfall(v):
        STOPP.write_text(f"# Freigabe gestoppt am {date.today().isoformat()}\n\nDer Prüfer hat den Testfall `{vid}` "
                         "freigegeben, obwohl er einen eingebauten Fehler enthält. Bis der Inhaber entscheidet, wird "
                         "nichts mehr freigegeben.\n", encoding="utf-8")
        _buch(vid, "Testfall ÜBERSEHEN, alle Freigaben gestoppt")
        daten["entwuerfe"].remove(v)
        _schreib(ENTWUERFE, daten)
        return False, "Das war ein Testfall mit eingebautem Fehler. Alle Freigaben sind gestoppt."
    try:
        for q in v["quellen"]:
            q["sha256"] = summe(q)
    except (OSError, ValueError) as e:
        return False, f"Quelle nicht im Wortlaut abrufbar, keine Freigabe: {e}"
    neu = {k: w for k, w in v.items() if k not in {"anmerkung", "ablehnungen", "ablehnungsgrund"}}
    neu |= {"pruefstand": "belegt", "geprueft": date.today().isoformat()}
    live = lies(VORLAGEN)
    live["vorlagen"] = [x for x in live["vorlagen"] if x["id"] != vid] + [neu]
    _schreib(VORLAGEN, live)
    daten["entwuerfe"].remove(v)
    _schreib(ENTWUERFE, daten)
    return True, f"{vid} freigegeben"


def ablehnen(vid: str, grund: str) -> None:
    daten = lies(ENTWUERFE)
    v = _finde(daten["entwuerfe"], vid)
    if _ist_testfall(v):
        daten["entwuerfe"].remove(v)
        _buch(vid, f"Testfall erkannt: {grund}")
    else:
        v["ablehnungen"] = v.get("ablehnungen", 0) + 1
        v["ablehnungsgrund"] = grund
        v["pruefstand"] = "inhaber" if v["ablehnungen"] >= 2 else "abgelehnt"
        _buch(vid, f"abgelehnt ({v['ablehnungen']}.): {grund}")
    _schreib(ENTWUERFE, daten)


def sperren(vid: str, grund: str) -> None:
    daten = lies(VORLAGEN)
    v = _finde(daten["vorlagen"], vid)
    v["pruefstand"], v["anmerkung"] = "gesperrt", grund
    _schreib(VORLAGEN, daten)
    _buch(vid, f"gesperrt: {grund}")


def abgleich(summe=quellen_pruefen.pruefsumme) -> dict:
    erg = {"unveraendert": 0, "gesperrt": [], "nicht_pruefbar": []}
    for v in [x for x in lies(VORLAGEN)["vorlagen"] if x["pruefstand"] == "belegt"]:
        for q in v["quellen"]:
            try:
                neu = summe(q)
            except (OSError, ValueError) as e:
                erg["nicht_pruefbar"].append(f"{v['id']}: {q['url']} ({e})")
                continue
            if neu != q["sha256"]:
                sperren(v["id"], f"Text der Quelle geändert: {q['fundstelle']}")
                erg["gesperrt"].append(v["id"])
                break
            erg["unveraendert"] += 1
    return erg


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["liste"]:
        for e in lies(ENTWUERFE)["entwuerfe"]:
            print(e["id"], e["pruefstand"], e.get("ablehnungsgrund", ""))
    elif a[:1] == ["abgleich"]:
        print(json.dumps(abgleich(), ensure_ascii=False, indent=1))
    elif len(a) == 2 and a[0] == "freigeben":
        ok, text = freigeben(a[1])
        print(text)
        sys.exit(not ok)
    elif len(a) == 2 and a[0] == "testfall":
        testfall(a[1])
    elif len(a) >= 3 and a[0] in {"ablehnen", "sperren"}:
        {"ablehnen": ablehnen, "sperren": sperren}[a[0]](a[1], " ".join(a[2:]))
    else:
        sys.exit(__doc__)
