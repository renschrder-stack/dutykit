"""Quellenüberwachung: ruft die Primärquellen ab und vergleicht sie mit der Prüfsumme vom Prüfzeitpunkt.

  python scripts/quellen_pruefen.py                 Abgleich; Exit 1 bei Abweichung (Gesetzestext hat sich geändert)
  python scripts/quellen_pruefen.py --schreiben     zusätzlich Zeitstempel/Ergebnis in pflichten.json (_pruefung)
  python scripts/quellen_pruefen.py --neu-hashen ID [ID...]
        Prüfsummen NEU setzen – nur nachdem der geänderte Text gelesen und der Eintrag angepasst wurde.

Pro Eintrag steht unter "pruefquellen" eine Liste {url, anker?, ende?, laenge?, sha256, ersatz?}. Abrufprobleme sind
Warnungen, keine Abweichungen. Hinweis: eur-lex-Adressen mit CELEX liefern die Urfassung; spätere Änderungen von
EU-Rechtsakten erkennt dieser Abgleich nur, wenn der ändernde Rechtsakt selbst als Quelle eingetragen ist.

Abrufwege (seit 29.12.2026):
- EUR-Lex-Adressen mit CELEX werden über Cellar abgerufen, die Schnittstelle des Amts für Veröffentlichungen der EU
  (gleicher amtlicher Text, gleiche Prüfsumme). EUR-Lex selbst sperrt automatische Abrufe nach dem ersten Aufruf.
- gesetze-im-internet.de mit Pause zwischen den Abrufen und mehr Versuchen.
- Scheitert der Abruf und hat die Quelle ein "ersatz" {abk, anker, ende, sha256}, wird der Paragraph im
  Rechtsinformationsportal des Bundes (BMJ, rechtsinformationen.bund.de, Testphase) geprüft, in der aktuellen Fassung
  des Gesetzes mit diesem Kürzel. Eigene Prüfsumme, weil das Portal ein anderes Seitenformat hat.
"""
import hashlib
import html
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

KATALOG = Path(__file__).parent.parent / "pflichten.json"
UA = "DutyKit-Quellenpruefung/1.0 (+https://github.com/renschrder-stack/dutykit)"
CELLAR = "https://publications.europa.eu/resource/celex/"
PORTAL = "https://testphase.rechtsinformationen.bund.de"
PAUSE_GII = 3  # Sekunden zwischen Abrufen bei gesetze-im-internet.de


def normalisieren(roh: str, anker: str = "", ende: str = "", laenge: int = 0, url: str = "") -> str:
    t = re.sub(r"(?s)<(script|style).*?</\1>", " ", roh)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    t = re.sub(r"\s+", " ", t).strip()
    if "gesetze-im-internet.de" in url and not anker:
        a, b = t.find("Nichtamtliches Inhaltsverzeichnis"), t.find("zum Seitenanfang")
        if a == -1:  # Fehler- oder Sperrseite statt Gesetzestext: nicht prüfbar, nicht "geändert"
            raise ValueError("kein Gesetzestext auf der Seite")
        t = t[a:b if b > a else None]
    if anker:
        i = t.find(anker)
        if i == -1:
            raise ValueError(f"Anker nicht gefunden: {anker!r}")
        t = t[i:]
        if ende:
            j = t.find(ende, len(anker))
            t = t[:j] if j != -1 else t
        if laenge:
            t = t[:laenge]
    return t


def _holen(url: str, accept: str = "", sprache: str = "") -> str:
    kopf = {"User-Agent": UA}
    if accept:
        kopf["Accept"] = accept
    if sprache:
        kopf["Accept-Language"] = sprache
    with urllib.request.urlopen(urllib.request.Request(url, headers=kopf), timeout=60) as r:
        return r.read().decode("utf-8", errors="ignore")


def cellar_adresse(url: str) -> str:
    """EUR-Lex-Adresse mit CELEX-Nummer -> Cellar-Adresse desselben Rechtsakts, sonst ''."""
    m = re.search(r"CELEX:(\w+)", url) if "eur-lex.europa.eu" in url else None
    return CELLAR + m.group(1) if m else ""


def _cellar(url: str) -> str:
    for accept in ("application/xhtml+xml", "text/html"):  # ältere Rechtsakte gibt es nur als HTML
        try:
            t = _holen(url, accept, "de")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                continue
            raise
        if len(t) > 1000:
            return t
    raise OSError("Cellar: kein deutscher Text")


def abrufen(url: str) -> str:
    cellar = cellar_adresse(url)
    letzter = None
    for versuch in range(4):
        try:
            if cellar:
                return _cellar(cellar)
            if "gesetze-im-internet.de" in url:
                time.sleep(PAUSE_GII)
            t = _holen(url)
            if len(t) < 500:
                raise OSError(f"leere Antwort ({len(t)} Zeichen)")
            return t
        except Exception as e:  # Netz/Dienst
            letzter = e
            if versuch < 3:
                time.sleep(5 * 2 ** versuch)
    raise OSError(str(letzter))


_portal_cache: dict = {}


def portal_abrufen(abk: str) -> str:
    """Aktuelle Fassung eines Gesetzes aus dem Rechtsinformationsportal des Bundes, gesucht über das Kürzel."""
    if abk not in _portal_cache:
        suche = json.loads(_holen(f"{PORTAL}/v1/legislation?size=100&searchTerm={urllib.request.quote(abk)}",
                                  "application/json"))
        treffer = [m["item"] for m in suche.get("member", [])
                   if (m["item"].get("abbreviation") or "").lower() == abk.lower()
                   and m["item"].get("legislationLegalForce") == "InForce"]
        if not treffer:
            raise OSError(f"Bundesportal: {abk} nicht gefunden")
        meta = json.loads(_holen(PORTAL + treffer[0]["@id"], "application/json"))
        html_url = [e["contentUrl"] for e in meta.get("encoding", []) if e.get("encodingFormat") == "text/html"]
        if not html_url:
            raise OSError(f"Bundesportal: kein HTML für {abk}")
        _portal_cache[abk] = _holen(PORTAL + html_url[0], "text/html")
    return _portal_cache[abk]


def pruefsumme(q: dict, roh: str | None = None) -> str:
    text = normalisieren(roh if roh is not None else abrufen(q["url"]), q.get("anker", ""), q.get("ende", ""),
                         q.get("laenge", 0), q["url"])
    return hashlib.sha256(text.encode()).hexdigest()


def alle_eintraege(daten: dict):
    for land, liste in daten.items():
        if isinstance(liste, list):
            yield from liste


def abgleichen(daten: dict, abruf=abrufen, ersatz_abruf=portal_abrufen) -> dict:
    ok, abweichungen, warnungen = 0, [], []
    wege = {"Cellar": 0, "Bundesportal": 0}
    for e in alle_eintraege(daten):
        for q in e.get("pruefquellen", []):
            try:
                neu, soll = pruefsumme(q, abruf(q["url"])), q["sha256"]
                if cellar_adresse(q["url"]):
                    wege["Cellar"] += 1
            except (OSError, ValueError) as ex:
                er = q.get("ersatz")
                if not er:
                    warnungen.append(f"{e['id']}: {q['url']} nicht prüfbar ({ex})")
                    continue
                try:
                    neu = pruefsumme({"url": "", **er}, ersatz_abruf(er["abk"]))
                    soll = er["sha256"]
                    wege["Bundesportal"] += 1
                except (OSError, ValueError, KeyError) as ex2:
                    warnungen.append(f"{e['id']}: {q['url']} nicht prüfbar ({ex}; Bundesportal: {ex2})")
                    continue
            if neu == soll:
                ok += 1
            else:
                abweichungen.append(f"{e['id']}: Text geändert seit {e['geprueft']} – {q['url']}")
    return {"unveraendert": ok, "abweichungen": abweichungen, "warnungen": warnungen, "wege": wege}


if __name__ == "__main__":
    args = sys.argv[1:]
    daten = json.loads(KATALOG.read_text(encoding="utf-8"))
    if "--neu-hashen" in args:
        ids = set(args[args.index("--neu-hashen") + 1:])
        for e in alle_eintraege(daten):
            if not ids or e["id"] in ids:
                for q in e.get("pruefquellen", []):
                    q["sha256"] = pruefsumme(q)
                    print("gesetzt", e["id"], q["url"])
                    if q.get("ersatz"):
                        er = q["ersatz"]
                        er["sha256"] = pruefsumme({"url": "", **er}, portal_abrufen(er["abk"]))
                        print("gesetzt", e["id"], "Bundesportal", er["abk"], er["anker"][:30])
        KATALOG.write_text(json.dumps(daten, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        sys.exit(0)
    erg = abgleichen(daten)
    for x in erg["abweichungen"]:
        print("ABWEICHUNG", x)
    for x in erg["warnungen"]:
        print("WARNUNG   ", x)
    print(f"{erg['unveraendert']} Quellen unverändert, {len(erg['abweichungen'])} Abweichungen, {len(erg['warnungen'])} Warnungen"
          f" (davon geprüft über Cellar: {erg['wege']['Cellar']}, über das Bundesportal: {erg['wege']['Bundesportal']})")
    if "--schreiben" in args:
        daten["_pruefung"] = {"zuletzt_abgeglichen": date.today().isoformat(), "quellen_unveraendert": erg["unveraendert"],
                              "abweichungen": len(erg["abweichungen"]), "nicht_pruefbar": len(erg["warnungen"]),
                              "ueber_cellar": erg["wege"]["Cellar"], "ueber_bundesportal": erg["wege"]["Bundesportal"]}
        KATALOG.write_text(json.dumps(daten, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sys.exit(1 if erg["abweichungen"] else 0)
