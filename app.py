"""DutyKit – Online-Betrieb: MCP über Streamable HTTP unter /mcp.

Freistufe: ohne Konto, Tageslimit pro IP (DUTYKIT_FREI_PRO_TAG, Standard 200 Aufrufe).
Bezahlstufe: liegt fertig in billing.py, bleibt aus, solange DUTYKIT_BILLING=0 („Schalter").

Start lokal:  uv run --with "mcp>=2" --with uvicorn uvicorn app:app --port 8080
"""
import hashlib
import json
import os
import re
import time
from collections import defaultdict

import pflichtwerk_server  # registriert die Werkzeuge
import billing
from mcp.server.transport_security import TransportSecuritySettings

FREI_PRO_TAG = int(os.environ.get("DUTYKIT_FREI_PRO_TAG", "200"))
ERLAUBTE_HOSTS = [h.strip() for h in os.environ.get("DUTYKIT_HOSTS", "localhost,127.0.0.1").split(",") if h.strip()]

os.environ.setdefault("DUTYKIT_PROTOKOLL", "0")  # Freistufe: nichts serverseitig speichern
pflichtwerk_server.PROTOKOLL_AN = os.environ["DUTYKIT_PROTOKOLL"] == "1"

_mcp_app = pflichtwerk_server.mcp.streamable_http_app(
    stateless_http=True, json_response=False, host="0.0.0.0",
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=ERLAUBTE_HOSTS + [h + ":*" for h in ERLAUBTE_HOSTS],
        allowed_origins=["https://" + h for h in ERLAUBTE_HOSTS] + ["http://localhost:*"],
    ),
)

_zaehler: dict[tuple[str, str], int] = defaultdict(int)
STATISTIK = os.environ.get("DUTYKIT_STATISTIK_DATEI", "/data/statistik.json")


def _statistik(body: bytes) -> None:
    """Anonyme Tageszählung je Werkzeug (keine IP, keine Eingaben) für den Wochenbericht."""
    try:
        name = json.loads(body).get("params", {}).get("name", "?")
    except Exception:
        name = "?"
    tag = time.strftime("%Y-%m-%d", time.gmtime())
    try:
        with open(STATISTIK, encoding="utf-8") as f:
            daten = json.load(f)
    except Exception:
        daten = {}
    daten.setdefault(tag, {}).setdefault(name, 0)
    daten[tag][name] += 1
    try:
        with open(STATISTIK, "w", encoding="utf-8") as f:
            json.dump(daten, f)
    except OSError:
        pass  # Statistik darf den Dienst nie stören


WERKZEUGE = frozenset({"angebot", "katalog_status", "pflichten", "ki_hinweis", "vat_pruefen",
                       "rechnung_vorpruefen", "werbung_vorpruefen", "vorlagen_suchen", "vorlage_holen"})


AUFRUFER = os.environ.get("DUTYKIT_AUFRUFER_DATEI", "/data/aufrufer.json")
_salz: tuple[str, bytes] = ("", b"")           # (Tag, Zufallswert) – nur im Arbeitsspeicher, jeden Tag neu
_kennungen: dict[str, set[str]] = {}           # Werkzeug -> Kennungen des laufenden Tages, nur im Arbeitsspeicher
_basis: dict[str, int] = {}                    # Werkzeug -> Zahl, die vor einem Neustart heute schon auf der Platte stand


def _aufrufer_zaehlen(werkzeug: str, ip: str, user_agent: str, datei: str | None = None, tag: str | None = None) -> None:
    """Zählt je Tag und Werkzeug unterschiedliche Aufrufer. Auf die Platte kommt nur die Zahl je Tag.

    Kennung = Hash aus IP-Adresse, User-Agent und einem Zufallswert, der jeden Tag (UTC) neu gewürfelt und nie
    gespeichert wird. Kennungen liegen nur im Arbeitsspeicher. Nach einem Neustart des Dienstes sind sie weg; die
    bis dahin gezählten Aufrufer des Tages bleiben als Zahl stehen, derselbe Aufrufer kann dann ein zweites Mal zählen.
    """
    global _salz
    tag = tag or time.strftime("%Y-%m-%d", time.gmtime())
    pfad = datei or AUFRUFER
    try:
        with open(pfad, encoding="utf-8") as f:
            daten = json.load(f)
    except Exception:
        daten = {}
    if _salz[0] != tag:  # neuer Tag oder Neustart: neuer Zufallswert, alte Kennungen verwerfen
        _salz = (tag, os.urandom(32))
        _kennungen.clear()
        _basis.clear()
        _basis.update(daten.get(tag, {}))
    kennung = hashlib.sha256(_salz[1] + ip.encode() + b"\x00" + user_agent.encode()).hexdigest()
    heute = daten.setdefault(tag, {})
    for schluessel in (werkzeug, "_alle"):
        _kennungen.setdefault(schluessel, set()).add(kennung)
        heute[schluessel] = _basis.get(schluessel, 0) + len(_kennungen[schluessel])
    try:
        with open(pfad, "w", encoding="utf-8") as f:
            json.dump(daten, f)
    except OSError:
        pass  # Zählung darf den Dienst nie stören


def aufrufer_zusammenfassung(heute: str | None = None, datei: str | None = None) -> dict:
    """Unterschiedliche Aufrufer je Tag (letzte 14 Tage). Tageswerte lassen sich nicht zu Wochen-Nutzern verrechnen."""
    from datetime import date, timedelta
    try:
        with open(datei or AUFRUFER, encoding="utf-8") as f:
            daten = json.load(f)
    except Exception:
        daten = {}
    tag0 = date.fromisoformat(heute) if heute else date.today()
    je_tag = {}
    for i in range(14):
        t = (tag0 - timedelta(days=i)).isoformat()
        if t in daten:
            je_tag[t] = {"alle": daten[t].get("_alle", 0),
                         "je_werkzeug": {k: v for k, v in daten[t].items() if k != "_alle"}}
    return {"je_tag": je_tag,
            "hinweis": "Unterschiedliche Aufrufer je Tag (UTC), ohne Prüfsonden und ohne den Prüfagenten. Kennung ist ein "
                       "Hash aus IP-Adresse, User-Agent und einem täglich neuen Zufallswert; gespeichert wird nur die "
                       "Zahl. Derselbe Aufrufer zählt an jedem Tag neu, Tageswerte ergeben deshalb keine Wochen-Nutzer. "
                       "Nach einem Neustart des Dienstes kann ein Aufrufer am selben Tag doppelt zählen. Zählung seit "
                       "dem Tag der Einführung; frühere Tage fehlen."}


def _kopf(scope, name: bytes) -> str:
    for k, v in scope.get("headers", []):
        if k == name:
            return v.decode("latin-1")
    return ""


def _werkzeugname(body: bytes) -> str:
    try:
        return json.loads(body).get("params", {}).get("name", "?")
    except Exception:
        return "?"


def _ist_sonde(werkzeug: str) -> bool:
    """Automatische Prüfdienste (z. B. Verzeichnisse) rufen Werkzeuge auf, die es nicht gibt, etwa
    __verifymcp_auth_probe_… oder evyai_mcp_check_probe. Jeder unbekannte Werkzeugname zählt deshalb als Prüfsonde."""
    return werkzeug not in WERKZEUGE


def _eigene_pruefung(scope) -> bool:
    """Eigene Prüfläufe (Prüfagent) kennzeichnen sich per User-Agent und zählen nicht in die Nutzungsstatistik."""
    for k, v in scope.get("headers", []):
        if k == b"user-agent" and b"dutykit-pruefagent" in v.lower():
            return True
    return False


def statistik_zusammenfassung(heute: str | None = None, datei: str | None = None) -> dict:
    """Anonyme Nutzung: letzte 7 Tage gegen die 7 Tage davor, Prüfsonden getrennt (keine IP, keine Eingaben)."""
    from datetime import date, timedelta
    try:
        with open(datei or STATISTIK, encoding="utf-8") as f:
            daten = json.load(f)
    except Exception:
        daten = {}
    tag0 = date.fromisoformat(heute) if heute else date.today()

    def woche(ende_offset: int) -> dict:
        tage = [(tag0 - timedelta(days=ende_offset + i)).isoformat() for i in range(7)]
        je: dict[str, int] = {}
        sonden = 0
        for t in tage:
            for werkzeug, n in daten.get(t, {}).items():
                if _ist_sonde(werkzeug):
                    sonden += n
                else:
                    je[werkzeug] = je.get(werkzeug, 0) + n
        return {"von": tage[-1], "bis": tage[0], "aufrufe": sum(je.values()), "je_werkzeug": je, "pruefsonden": sonden}

    jetzt, vorher = woche(0), woche(7)
    ver = None if vorher["aufrufe"] == 0 else round((jetzt["aufrufe"] - vorher["aufrufe"]) * 100 / vorher["aufrufe"])
    return {"woche_aktuell": jetzt, "woche_vorher": vorher, "veraenderung_prozent": ver,
            "hinweis": "Zählt Werkzeugaufrufe, keine Nutzer. Automatische Prüfsonden sind getrennt ausgewiesen, Prüfläufe "
                       "des Prüfagenten (User-Agent DutyKit-Pruefagent) werden nicht gezählt. Alle Zeiten UTC."}


SEITEN = os.environ.get("DUTYKIT_SEITEN_DATEI", "/data/seiten.json")
_SEITE_OK = re.compile(r"^[a-z0-9-]{1,40}$")
_GIF = bytes.fromhex("47494638396101000100800000000000ffffff21f90401000000002c00000000010001000002024401003b")


def _seite_zaehlen(query: bytes, datei: str | None = None) -> None:
    """Zählt einen Seitenaufruf je Tag und Seitenname. Keine IP, kein Cookie, kein User-Agent, kein Referrer."""
    m = re.search(rb"(?:^|&)s=([^&]*)", query)
    name = m.group(1).decode("ascii", "ignore") if m else ""
    if not _SEITE_OK.match(name):
        return
    _tageszahl_erhoehen(datei or SEITEN, name)


def _tageszahl_erhoehen(datei: str, name: str) -> None:
    """Erhöht in `datei` die Zahl für heute (UTC) und `name`. Gespeichert wird nur Tag, Name, Zahl."""
    tag = time.strftime("%Y-%m-%d", time.gmtime())
    try:
        with open(datei, encoding="utf-8") as f:
            daten = json.load(f)
    except Exception:
        daten = {}
    heute = daten.setdefault(tag, {})
    if name not in heute and len(heute) >= 40:  # erfundene Seitennamen können die Datei nicht aufblähen
        return
    heute[name] = heute.get(name, 0) + 1
    try:
        with open(datei, "w", encoding="utf-8") as f:
            json.dump(daten, f)
    except OSError:
        pass  # Zähler darf den Dienst nie stören


KLICKS = os.environ.get("DUTYKIT_KLICKS_DATEI", "/data/klicks.json")
KLICK_ZIELE = {"verbinden": "/#connect"}  # feste Liste: keine offene Weiterleitung


def _klick_ziel(query: bytes) -> tuple[str, str]:
    """Liest Ziel und Herkunftsseite eines Klicks auf den nächsten Schritt. Unbekanntes Ziel: Startseite, keine Zählung."""
    z = re.search(rb"(?:^|&)z=([^&]*)", query)
    s = re.search(rb"(?:^|&)s=([^&]*)", query)
    ziel = z.group(1).decode("ascii", "ignore") if z else ""
    seite = s.group(1).decode("ascii", "ignore") if s else ""
    if ziel not in KLICK_ZIELE or not _SEITE_OK.match(seite):
        return "/", ""
    return KLICK_ZIELE[ziel], seite


HERKUNFT = os.environ.get("DUTYKIT_HERKUNFT_DATEI", "/data/herkunft.json")
KOPIEN = os.environ.get("DUTYKIT_KOPIEN_DATEI", "/data/kopien.json")
_DOMAIN_OK = re.compile(r"^(?=.{4,80}$)[a-z0-9-]+(\.[a-z0-9-]+)+$")
EIGENE_DOMAINS = {"dutykit.dev"}


def _herkunft_zaehlen(query: bytes, datei: str | None = None) -> None:
    """Zählt die Domain der verweisenden Seite (von /dk.js gemeldet). Nur Domain, nie Pfad, keine IP, kein Cookie."""
    m = re.search(rb"(?:^|&)d=([^&]*)", query)
    domain = m.group(1).decode("ascii", "ignore").lower() if m else ""
    domain = domain.removeprefix("www.")
    if not _DOMAIN_OK.match(domain) or domain in EIGENE_DOMAINS:
        return
    _tageszahl_erhoehen(datei or HERKUNFT, domain)


def _kopie_zaehlen(query: bytes, datei: str | None = None) -> None:
    """Zählt einen Klick auf den Kopierknopf je Tag und Seite."""
    m = re.search(rb"(?:^|&)s=([^&]*)", query)
    seite = m.group(1).decode("ascii", "ignore") if m else ""
    if _SEITE_OK.match(seite):
        _tageszahl_erhoehen(datei or KOPIEN, seite)


_HINWEIS_HERKUNFT = ("Zählt Seitenaufrufe nach Domain der verweisenden Seite, gemeldet vom eigenen Skript /dk.js. "
                     "Nur die Domain, nie die volle Adresse; keine IP-Adresse, kein Cookie. Direkte Aufrufe, Aufrufe "
                     "ohne Skript und verweisende Seiten, die keine Herkunft mitsenden, fehlen. Höchstens 40 Domains je Tag.")
_HINWEIS_KOPIEN = ("Zählt Klicks auf den Kopierknopf (Verbindungsbefehl oder Adresse) je Tag und Seite. "
                   "Keine IP-Adresse, kein Cookie.")

_HINWEIS_SEITEN = ("Zählt geladene Zählbilder der Website, keine Besucher. Keine IP-Adresse, kein Cookie. "
                   "Abrufe ohne Bilder (z. B. llms.txt, viele Agenten) werden nicht erfasst. "
                   "je_tag: Summe je Tag (UTC) der letzten 28 Tage ab dem ersten gezählten Tag.")
_HINWEIS_KLICKS = ("Zählt Klicks auf den nächsten Schritt (Verbinden) je Tag und Seite, auf der geklickt wurde. "
                   "Keine IP-Adresse, kein Cookie. Seit 23.12.2026 zählen nur Klicks, die der Browser als vom Menschen "
                   "ausgelöst und von einer Seite von dutykit.dev kommend meldet (Sec-Fetch-User, Sec-Fetch-Site); "
                   "direkte Abrufe des Links und der Prüfagent zählen nicht. Ältere Browser ohne diese Angaben fehlen. "
                   "Werte bis 21.12.2026 enthalten automatische Abrufe, bis 23.12.2026 möglicherweise noch direkte.")


def klicks_zusammenfassung(heute: str | None = None, datei: str | None = None) -> dict:
    """Klicks auf den nächsten Schritt: gleiche Form wie die Seitenaufrufe."""
    return seiten_zusammenfassung(heute, datei or KLICKS, _HINWEIS_KLICKS)


def herkunft_zusammenfassung(heute: str | None = None, datei: str | None = None) -> dict:
    """Herkunft nach Domain: gleiche Form wie die Seitenaufrufe, Schlüssel je_domain."""
    return seiten_zusammenfassung(heute, datei or HERKUNFT, _HINWEIS_HERKUNFT, "je_domain")


def kopien_zusammenfassung(heute: str | None = None, datei: str | None = None) -> dict:
    """Klicks auf den Kopierknopf: gleiche Form wie die Seitenaufrufe."""
    return seiten_zusammenfassung(heute, datei or KOPIEN, _HINWEIS_KOPIEN)


def seiten_zusammenfassung(heute: str | None = None, datei: str | None = None, hinweis: str = _HINWEIS_SEITEN,
                           schluessel: str = "je_seite") -> dict:
    """Seitenaufrufe der Website: letzte 7 Tage gegen die 7 Tage davor, dazu Tagessummen der letzten 28 Tage."""
    from datetime import date, timedelta
    try:
        with open(datei or SEITEN, encoding="utf-8") as f:
            daten = json.load(f)
    except Exception:
        daten = {}
    tag0 = date.fromisoformat(heute) if heute else date.today()

    def woche(ende_offset: int) -> dict:
        je: dict[str, int] = {}
        for i in range(7):
            for seite, n in daten.get((tag0 - timedelta(days=ende_offset + i)).isoformat(), {}).items():
                je[seite] = je.get(seite, 0) + n
        return {"aufrufe": sum(je.values()), schluessel: dict(sorted(je.items(), key=lambda x: -x[1]))}

    erster = min(daten) if daten else ""
    je_tag = {}
    for i in range(27, -1, -1):
        t = (tag0 - timedelta(days=i)).isoformat()
        if erster and t >= erster:
            je_tag[t] = sum(daten.get(t, {}).values())
    return {"woche_aktuell": woche(0), "woche_vorher": woche(7), "je_tag": je_tag, "hinweis": hinweis}


def _client_ip(scope) -> str:
    for k, v in scope.get("headers", []):
        if k == b"x-forwarded-for":  # gesetzt vom Reverse-Proxy (Caddy)
            return v.decode().split(",")[0].strip()
    return (scope.get("client") or ("?", 0))[0]


async def _antwort(send, status: int, daten: dict) -> None:
    body = json.dumps(daten, ensure_ascii=False).encode()
    await send({"type": "http.response.start", "status": status,
                "headers": [(b"content-type", b"application/json; charset=utf-8")]})
    await send({"type": "http.response.body", "body": body})


async def app(scope, receive, send):
    if scope["type"] == "lifespan":
        return await _mcp_app(scope, receive, send)
    if scope["type"] == "http" and scope["path"] == "/health":
        return await _antwort(send, 200, {"ok": True, "billing": billing.AKTIV,
                                           "nutzung": statistik_zusammenfassung(),
                                           "aufrufer": aufrufer_zusammenfassung(),
                                           "seiten": seiten_zusammenfassung(),
                                           "klicks": klicks_zusammenfassung(),
                                           "herkunft": herkunft_zusammenfassung(),
                                           "kopien": kopien_zusammenfassung()})
    if scope["type"] == "http" and scope["path"] == "/mcp/k" and scope["method"] == "GET":
        ort, seite = _klick_ziel(scope.get("query_string", b""))
        # Nur echte Klicks: vom Menschen ausgelöste Navigation (Sec-Fetch-User) von einer eigenen Seite aus
        # (Sec-Fetch-Site same-origin). Direkte Abrufe des Links, auch aus Headless-Browsern, zählen nicht.
        if (seite and not _eigene_pruefung(scope) and _kopf(scope, b"sec-fetch-user") == "?1"
                and _kopf(scope, b"sec-fetch-site") == "same-origin"):
            _tageszahl_erhoehen(KLICKS, seite)
        await send({"type": "http.response.start", "status": 302,
                    "headers": [(b"location", ort.encode()), (b"cache-control", b"no-store")]})
        return await send({"type": "http.response.body", "body": b""})
    zaehlbilder = {"/mcp/z.gif": _seite_zaehlen, "/mcp/h": _herkunft_zaehlen, "/mcp/c": _kopie_zaehlen}
    if scope["type"] == "http" and scope["path"] in zaehlbilder and scope["method"] == "GET":
        if not _eigene_pruefung(scope):
            zaehlbilder[scope["path"]](scope.get("query_string", b""))
        await send({"type": "http.response.start", "status": 200,
                    "headers": [(b"content-type", b"image/gif"), (b"cache-control", b"no-store")]})
        return await send({"type": "http.response.body", "body": _GIF})
    if scope["type"] == "http" and scope["path"].startswith("/mcp") and scope["method"] == "POST":
        # Body puffern: nur echte Werkzeugaufrufe (tools/call) zählen, nicht Handshake/Listen.
        teile, mehr = [], True
        while mehr:
            msg = await receive()
            teile.append(msg.get("body", b""))
            mehr = msg.get("more_body", False)
        body = b"".join(teile)
        geliefert = False
        original = receive

        async def receive():  # noqa: F811 – liefert den gepufferten Body erneut aus
            nonlocal geliefert
            if not geliefert:
                geliefert = True
                return {"type": "http.request", "body": body, "more_body": False}
            return await original()  # danach echte Ereignisse (z. B. Verbindungsabbruch)

        if b'"tools/call"' not in body:
            return await _mcp_app(scope, receive, send)
        if not _eigene_pruefung(scope):
            _statistik(body)
            werkzeug = _werkzeugname(body)
            if not _ist_sonde(werkzeug):
                _aufrufer_zaehlen(werkzeug, _client_ip(scope), _kopf(scope, b"user-agent"))
        if billing.AKTIV:
            schluessel = billing.schluessel_aus_headern(scope.get("headers", []))
            if schluessel:
                if not billing.pruefe_und_zaehle(schluessel):
                    return await _antwort(send, 402, {"fehler": "API-Schlüssel ungültig oder Abo inaktiv"})
                return await _mcp_app(scope, receive, send)
        tag = time.strftime("%Y-%m-%d", time.gmtime())
        key = (_client_ip(scope), tag)
        if _zaehler[key] >= FREI_PRO_TAG:
            return await _antwort(send, 429, {"fehler": f"Freikontingent ({FREI_PRO_TAG}/Tag) erschöpft",
                                              "info": "https://dutykit.dev"})
        _zaehler[key] += 1
        if len(_zaehler) > 50000:  # alte Tage verwerfen
            for k in [k for k in _zaehler if k[1] != tag]:
                del _zaehler[k]
    return await _mcp_app(scope, receive, send)
