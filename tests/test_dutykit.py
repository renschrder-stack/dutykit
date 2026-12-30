import json
import os
import sys
from pathlib import Path

os.environ["DUTYKIT_PROTOKOLL"] = "0"
sys.path.insert(0, str(Path(__file__).parent.parent))
sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

import katalog_pruefen
import pflichtwerk_server as s


def test_katalog_ist_gueltig():
    fehler, _ = katalog_pruefen.pruefen(max_alter=100000)
    assert fehler == []


def test_version_stimmt_mit_server_json():
    assert s.VERSION == json.loads((s.HIER / "server.json").read_text())["version"]


def test_pflichten_filtert_nach_taetigkeit():
    r = s.pflichten("de", "rechnung")
    assert r["pflichten"] and all("rechnung" in e["taetigkeiten"] for e in r["pflichten"])


def test_pflichten_unbekanntes_land():
    assert "fehler" in s.pflichten("XX")


def test_rechnung_unvollstaendig():
    r = s.rechnung_vorpruefen({"aussteller_name": "A"})
    assert r["bestanden"] is False and len(r["fehlende_angaben"]) >= 8


def test_rechnung_vollstaendig():
    r = s.rechnung_vorpruefen({
        "aussteller_name": "A GmbH", "aussteller_anschrift": "Str 1, 10115 Berlin", "empfaenger_name": "B",
        "empfaenger_anschrift": "Weg 2, 50667 Köln", "steuernummer_oder_ustid": "DE123456789",
        "datum": "2026-11-01", "rechnungsnummer": "R-1", "leistung": "10 Std Beratung",
        "leistungszeitpunkt": "2026-10", "netto": 100, "steuersatz": 19, "steuerbetrag": 19})
    assert r["bestanden"] is True and r["nachweis"]["pruefsumme_sha256"]


def test_rechnung_steuerbetrag_fehlt():
    r = s.rechnung_vorpruefen({"netto": 100, "steuersatz": 19})
    assert "Steuerbetrag" in r["fehlende_angaben"]


def test_rechnung_nur_de():
    assert "fehler" in s.rechnung_vorpruefen({}, land="LU")
    lu = s.rechnung_vorpruefen({}, land="LU")
    assert "pflichten(land='LU'" in lu["naechster_schritt"] and "Article 57bis" in lu["hinweis"]


def test_werbung_regeln():
    assert s.werbung_vorpruefen("email", "verbraucher", False)["erlaubt"] is False
    assert s.werbung_vorpruefen("email", "verbraucher", True)["erlaubt"] is True
    assert s.werbung_vorpruefen("email", "verbraucher", False, bestandskunde=True)["erlaubt"] is None
    assert s.werbung_vorpruefen("telefon", "unternehmen", False)["erlaubt"] is None
    assert s.werbung_vorpruefen("telefon", "verbraucher", False, bestandskunde=True)["erlaubt"] is False


def test_ki_hinweis_sprachen():
    for sprache in ("de", "fr", "en", "lb"):
        assert "Muster" in s.ki_hinweis("Muster", sprache)["text"]
    assert "fehler" in s.ki_hinweis("X", "xx")


def test_vat_format():
    assert "fehler" in s.vat_pruefen("!!")


def test_angebot_ehrlich_und_konsistent():
    a = s.angebot()
    assert a["gratis"]["aufrufe_pro_tag_pro_ip"] == 200
    assert a["bezahlstufe"]["verfuegbar"] is False
    assert [x["id"] for x in a["bezahlstufe"]["stufen"]] == ["gratis", "credits", "pro"]
    assert {e["id"] for e in a["enthalten"]} >= {"nachweis", "vies_live", "quelle_und_pruefstand"}
    assert a["katalog_stand"]["DE"]["gesamt"] >= a["katalog_stand"]["DE"]["belegt"] > 0
    assert "Frankreich" in " ".join(a["nicht_enthalten"])


import quellen_pruefen as qp


def test_pflichten_hat_frische_und_keine_pruefsummen():
    for e in s.pflichten("DE")["pflichten"]:
        assert "alter_tage" in e and isinstance(e["frisch"], bool) and "pruefquellen" not in e


def test_katalog_status():
    st = s.katalog_status()
    de = st["laender"]["DE"]
    assert de["gesamt"] == de["belegt"] + de["zu_pruefen"]
    assert st["quellenabgleich"]["abweichungen"] == 0


def test_normalisieren_gesetzesseite():
    html = "<html>kopf Nichtamtliches Inhaltsverzeichnis <b>§ 1</b> Text&nbsp;hier zum Seitenanfang fuss</html>"
    assert qp.normalisieren(html, url="https://www.gesetze-im-internet.de/x/__1.html") == "Nichtamtliches Inhaltsverzeichnis § 1 Text hier "


def test_fehlerseite_gilt_als_nicht_pruefbar():
    import pytest
    with pytest.raises(ValueError):
        qp.normalisieren("<html>Service Unavailable</html>", url="https://www.gesetze-im-internet.de/x/__1.html")


def test_normalisieren_anker_ende():
    assert qp.normalisieren("a Artikel 13 Text Artikel 14 mehr", "Artikel 13", "Artikel 14") == "Artikel 13 Text "


def test_abweichung_wird_erkannt():
    q = {"url": "https://x.test/", "anker": "A", "ende": "B"}
    q["sha256"] = qp.pruefsumme(q, "<p>A alt B</p>")
    daten = {"DE": [{"id": "de-x", "geprueft": "2026-01-01", "pruefquellen": [q]}]}
    assert qp.abgleichen(daten, lambda u: "<p>A alt B</p>")["abweichungen"] == []
    assert len(qp.abgleichen(daten, lambda u: "<p>A neu B</p>")["abweichungen"]) == 1
    assert len(qp.abgleichen(daten, lambda u: "<p>kein anker</p>")["warnungen"]) == 1


def test_eurlex_wird_ueber_cellar_abgerufen():
    assert qp.cellar_adresse("https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32016R0679") == \
        "https://publications.europa.eu/resource/celex/32016R0679"
    assert qp.cellar_adresse("https://www.gesetze-im-internet.de/bgb/__1.html") == ""


def test_ersatzquelle_springt_ein_wenn_hauptquelle_ausfaellt():
    er = {"abk": "XG", "anker": "§ 1 Titel (1)", "ende": "§ 2 "}
    er["sha256"] = qp.pruefsumme({"url": "", **er}, "<p>§ 1 Titel (1) Text § 2 Rest</p>")
    q = {"url": "https://www.gesetze-im-internet.de/xg/__1.html", "sha256": "alt", "ersatz": er}
    daten = {"DE": [{"id": "de-x", "geprueft": "2026-01-01", "pruefquellen": [q]}]}

    def faellt_aus(url):
        raise OSError("Connection reset by peer")
    erg = qp.abgleichen(daten, faellt_aus, lambda abk: "<p>§ 1 Titel (1) Text § 2 Rest</p>")
    assert erg["unveraendert"] == 1 and erg["wege"]["Bundesportal"] == 1 and not erg["warnungen"]
    erg = qp.abgleichen(daten, faellt_aus, lambda abk: "<p>§ 1 Titel (1) geändert § 2 Rest</p>")
    assert len(erg["abweichungen"]) == 1
    erg = qp.abgleichen(daten, faellt_aus, faellt_aus)
    assert len(erg["warnungen"]) == 1 and "Bundesportal" in erg["warnungen"][0]


def test_ersatzquellen_im_katalog_vollstaendig():
    for e in qp.alle_eintraege(json.loads(qp.KATALOG.read_text())):
        for q in e.get("pruefquellen", []):
            if "ersatz" in q:
                er = q["ersatz"]
                assert er["abk"] and er["anker"] and er["ende"] and len(er["sha256"]) == 64, e["id"]


def test_alle_belegten_gesetzesquellen_ueberwacht():
    import json
    d = json.loads((s.HIER / "pflichten.json").read_text(encoding="utf-8"))
    ohne = [e["id"] for e in qp.alle_eintraege(d)
            if e["pruefstand"] == "belegt" and "gesetze-im-internet.de" in e["quelle"] and not e.get("pruefquellen")]
    assert ohne == []


def test_pakete_verweisen_auf_existierende_eintraege():
    ids = {e["id"] for e in qp.alle_eintraege(s.KATALOG)}
    pakete = s.angebot()["pakete"]["liste"]
    assert [p["id"] for p in pakete] == ["rechnung", "werbung", "shop", "ki_kontakt"]
    for p in pakete:
        assert set(p["pflichten"]) <= ids, p["id"]
        for tool in p["tools"]:
            assert callable(getattr(s, tool.split("(")[0])), tool


def test_docker_image_enthaelt_alle_dateien_die_der_server_beim_start_liest():
    """Regression: fehlte server.json im Image, startete der Container in einer Endlosschleife."""
    import re, subprocess, sys, tempfile, shutil
    dockerfile = (s.HIER / "deploy" / "Dockerfile").read_text()
    kopiert = re.search(r"^COPY (.+) \./$", dockerfile, re.M).group(1).split()
    with tempfile.TemporaryDirectory() as t:
        for f in kopiert:
            shutil.copy(s.HIER / f, t)
        r = subprocess.run([sys.executable, "-c", "import app"], cwd=t, capture_output=True, text=True,
                           env={**__import__("os").environ, "PYTHONPATH": ""})
        assert r.returncode == 0, r.stderr[-500:]


def test_nutzungsstatistik_wochenvergleich_ohne_sonden(tmp_path):
    import app as a
    f = tmp_path / "st.json"
    f.write_text(json.dumps({
        "2026-11-02": {"pflichten": 4},                                   # Vorwoche (28.10.-03.11.)
        "2026-11-09": {"pflichten": 6, "__verifymcp_auth_probe_x__": 3},  # aktuelle Woche (04.-10.11.)
        "2026-11-10": {"vat_pruefen": 2}}))
    z = a.statistik_zusammenfassung("2026-11-10", str(f))
    assert z["woche_aktuell"]["aufrufe"] == 8 and z["woche_aktuell"]["pruefsonden"] == 3
    assert z["woche_vorher"]["aufrufe"] == 4 and z["veraenderung_prozent"] == 100
    assert "ip" not in json.dumps(z).lower().replace("pruefsonden", "")
    leer = a.statistik_zusammenfassung("2026-11-10", str(tmp_path / "gibt-es-nicht.json"))
    assert leer["woche_aktuell"]["aufrufe"] == 0 and leer["veraenderung_prozent"] is None


def test_eigene_pruefung_wird_erkannt():
    import app as a
    assert a._eigene_pruefung({"headers": [(b"user-agent", b"DutyKit-Pruefagent/1.0")]})
    assert not a._eigene_pruefung({"headers": [(b"user-agent", b"curl/8")]})


def test_seitenzaehler_ohne_ip_und_cookie(tmp_path):
    import app as a
    f = tmp_path / "seiten.json"
    a._seite_zaehlen(b"s=start", str(f))
    a._seite_zaehlen(b"x=1&s=start", str(f))
    a._seite_zaehlen(b"s=../../etc", str(f))      # ungültiger Name wird verworfen
    a._seite_zaehlen(b"", str(f))
    import time
    tag = time.strftime("%Y-%m-%d", time.gmtime())
    assert json.loads(f.read_text()) == {tag: {"start": 2}}  # nur Tag, Seitenname, Zahl
    for i in range(60):
        a._seite_zaehlen(f"s=erfunden-{i}".encode(), str(f))
    assert len(json.loads(f.read_text())[tag]) == 40
    z = a.seiten_zusammenfassung(tag, str(f))
    assert z["woche_aktuell"]["je_seite"]["start"] == 2 and z["woche_vorher"]["aufrufe"] == 0


def test_zaehlbild_antwortet_und_health_nennt_seiten(tmp_path, monkeypatch):
    import asyncio
    import app as a
    monkeypatch.setattr(a, "SEITEN", str(tmp_path / "s.json"))

    def abruf(pfad, query=b"", ua=b"x"):
        gesendet = []

        async def send(m):
            gesendet.append(m)

        async def receive():
            return {"type": "http.request", "body": b"", "more_body": False}

        asyncio.run(a.app({"type": "http", "path": pfad, "method": "GET", "query_string": query,
                           "headers": [(b"user-agent", ua)]}, receive, send))
        return gesendet

    r = abruf("/mcp/z.gif", b"s=blog")
    assert r[0]["status"] == 200 and (b"cache-control", b"no-store") in r[0]["headers"]
    assert not any(k == b"set-cookie" for k, _ in r[0]["headers"]) and r[1]["body"][:6] == b"GIF89a"
    abruf("/mcp/z.gif", b"s=blog", b"DutyKit-Pruefagent/1.0")  # eigene Prüfläufe zählen nicht
    h = json.loads(abruf("/health")[1]["body"])
    assert h["seiten"]["woche_aktuell"]["je_seite"] == {"blog": 1}


def test_jede_seite_hat_genau_ein_zaehlbild():
    for p in (s.HIER / "site").rglob("*.html"):
        assert p.read_text(encoding="utf-8").count('src="/mcp/z.gif?s=') == 1, p


def test_kleinbetragsrechnung_bis_250_euro():
    klein = {"aussteller_name": "A GmbH", "aussteller_anschrift": "Weg 1, 10115 Berlin", "datum": "2026-11-18",
             "leistung": "1 Buch", "brutto": 250, "steuersatz": 7}
    r = s.rechnung_vorpruefen(klein)
    assert r["bestanden"] and r["kleinbetragsrechnung"] and r["grundlage"].startswith("§ 33 UStDV")
    r = s.rechnung_vorpruefen({**klein, "steuersatz": None})
    assert not r["bestanden"] and r["fehlende_angaben"] == ["Steuersatz oder Hinweis auf Steuerbefreiung"]
    r = s.rechnung_vorpruefen({**klein, "brutto": 250.01})  # darüber gelten alle Angaben nach § 14 Abs. 4 UStG
    assert not r["bestanden"] and "kleinbetragsrechnung" not in r and r["grundlage"] == "§ 14 Abs. 4 UStG"


def test_unbekannte_werkzeugnamen_zaehlen_als_pruefsonde(tmp_path):
    import asyncio
    import app as a
    assert a.WERKZEUGE == {t.name for t in asyncio.run(s.mcp.list_tools())}
    f = tmp_path / "st.json"
    f.write_text(json.dumps({"2026-11-23": {"katalog_status": 2, "evyai_mcp_check_probe": 1, "__verifymcp_auth_probe_x": 3}}))
    z = a.statistik_zusammenfassung("2026-11-23", str(f))["woche_aktuell"]
    assert z["aufrufe"] == 2 and z["pruefsonden"] == 4 and z["je_werkzeug"] == {"katalog_status": 2}


def test_lu_gruendung_nennt_register_mit_pruefquelle():
    r = s.pflichten("LU", "gruendung")
    nach_id = {e["id"]: e for e in r["pflichten"]}
    for i in ("lu-rcs", "lu-rbe"):
        assert nach_id[i]["pruefstand"] == "belegt" and nach_id[i]["quelle"].startswith("https://legilux.public.lu/")
    kat = json.loads((s.HIER / "pflichten.json").read_text(encoding="utf-8"))
    for e in kat["LU"]:
        if e["id"] in ("lu-rcs", "lu-rbe", "lu-anbieterinfo", "lu-ueberwachung-beschaeftigte"):
            assert e["pruefquellen"] and all(len(q["sha256"]) == 64 for q in e["pruefquellen"])


def test_favicon_und_vorschaubild_auf_allen_seiten():
    site = s.HIER / "site"
    assert (site / "favicon.ico").read_bytes()[:4] == b"\x00\x00\x01\x00"
    assert (site / "og.png").read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
    for p in site.rglob("*.html"):
        t = p.read_text(encoding="utf-8")
        assert 'href="/favicon.ico"' in t and t.count('property="og:image" content="https://dutykit.dev/og.png"') == 1, p
        assert 'name="twitter:card"' in t, p


def test_lu_datenschutz_nennt_ueberwachung_von_beschaeftigten():
    r = s.pflichten("LU", "datenschutz")
    e = {x["id"]: x for x in r["pflichten"]}["lu-ueberwachung-beschaeftigte"]
    assert e["pruefstand"] == "belegt" and "CNPD" in e["pflicht"] and "15 Tagen" in e["pflicht"]


def test_katalog_status_nennt_naechsten_schritt():
    st = s.katalog_status()
    assert "pflichten(" in st["naechster_schritt"] and "rechnung_vorpruefen" in st["naechster_schritt"]


def test_unterschiedliche_aufrufer_je_tag_nur_zahl_auf_der_platte(tmp_path):
    import app as a
    f = str(tmp_path / "aufrufer.json")
    a._salz = ("", b"")
    for ip, ua in [("1.2.3.4", "A"), ("1.2.3.4", "A"), ("1.2.3.4", "B"), ("5.6.7.8", "A")]:
        a._aufrufer_zaehlen("pflichten", ip, ua, f, "2026-12-11")
    a._aufrufer_zaehlen("angebot", "1.2.3.4", "A", f, "2026-12-11")
    roh = (tmp_path / "aufrufer.json").read_text()
    assert json.loads(roh) == {"2026-12-11": {"pflichten": 3, "_alle": 3, "angebot": 1}}
    assert "1.2.3.4" not in roh and len(roh) < 100          # keine IP, keine Kennung auf der Platte
    salz_tag1 = a._salz[1]
    a._aufrufer_zaehlen("pflichten", "1.2.3.4", "A", f, "2026-12-12")  # neuer Tag: neuer Zufallswert, neu gezählt
    assert a._salz[1] != salz_tag1 and json.loads((tmp_path / "aufrufer.json").read_text())["2026-12-12"]["_alle"] == 1
    z = a.aufrufer_zusammenfassung("2026-12-12", f)
    assert z["je_tag"]["2026-12-11"] == {"alle": 3, "je_werkzeug": {"pflichten": 3, "angebot": 1}}


def test_aufrufer_zahl_bleibt_nach_neustart_stehen(tmp_path):
    import app as a
    f = str(tmp_path / "aufrufer.json")
    a._salz = ("", b"")
    a._aufrufer_zaehlen("pflichten", "1.2.3.4", "A", f, "2026-12-11")
    a._aufrufer_zaehlen("pflichten", "5.6.7.8", "A", f, "2026-12-11")
    a._salz = ("", b"")                                       # Neustart: Arbeitsspeicher leer
    a._aufrufer_zaehlen("pflichten", "9.9.9.9", "A", f, "2026-12-11")
    assert json.loads((tmp_path / "aufrufer.json").read_text())["2026-12-11"]["pflichten"] == 3


def test_health_zeigt_aufrufer_und_sonden_zaehlen_nicht(tmp_path, monkeypatch):
    import asyncio
    import app as a
    monkeypatch.setattr(a, "AUFRUFER", str(tmp_path / "au.json"))
    monkeypatch.setattr(a, "STATISTIK", str(tmp_path / "st.json"))
    a._salz = ("", b"")
    aufgerufen = []

    async def falsches_mcp(scope, receive, send):
        aufgerufen.append(1)

    monkeypatch.setattr(a, "_mcp_app", falsches_mcp)

    def post(name, ua):
        body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": name}}).encode()

        async def receive():
            return {"type": "http.request", "body": body, "more_body": False}

        async def send(m):
            pass

        asyncio.run(a.app({"type": "http", "path": "/mcp", "method": "POST", "client": ("7.7.7.7", 1),
                           "headers": [(b"user-agent", ua)]}, receive, send))

    post("pflichten", b"agent-x")
    post("pflichten", b"agent-x")
    post("evyai_mcp_check_probe", b"probe")          # Prüfsonde zählt nicht als Aufrufer
    post("pflichten", b"DutyKit-Pruefagent/1.0")     # eigener Prüflauf zählt nicht
    gesendet = []

    async def send(m):
        gesendet.append(m)

    async def receive():
        return {"type": "http.request", "body": b"", "more_body": False}

    asyncio.run(a.app({"type": "http", "path": "/health", "method": "GET", "headers": []}, receive, send))
    h = json.loads(gesendet[1]["body"])
    (tag, wert), = h["aufrufer"]["je_tag"].items()
    assert wert == {"alle": 1, "je_werkzeug": {"pflichten": 1}} and len(aufgerufen) == 4


def test_seiten_je_tag_letzte_28_tage(tmp_path):
    import app as a
    f = tmp_path / "s.json"
    f.write_text(json.dumps({"2026-11-01": {"start": 9}, "2026-12-10": {"start": 2, "blog": 1}, "2026-12-12": {"start": 4}}))
    z = a.seiten_zusammenfassung("2026-12-12", str(f))["je_tag"]
    assert len(z) == 28 and list(z)[-1] == "2026-12-12" and "2026-11-01" not in z   # nur die letzten 28 Tage
    assert z["2026-12-10"] == 3 and z["2026-12-11"] == 0 and z["2026-12-12"] == 4      # Tage ohne Aufruf stehen mit 0 da
    f.write_text(json.dumps({"2026-12-11": {"start": 1}}))
    assert a.seiten_zusammenfassung("2026-12-12", str(f))["je_tag"] == {"2026-12-11": 1, "2026-12-12": 0}  # nicht vor dem ersten Zähltag


def test_klick_auf_naechsten_schritt_zaehlt_ohne_ip_und_cookie(tmp_path, monkeypatch):
    import asyncio
    import app as a
    monkeypatch.setattr(a, "KLICKS", str(tmp_path / "k.json"))
    monkeypatch.setattr(a, "SEITEN", str(tmp_path / "s.json"))

    def abruf(pfad, query=b"", ua=b"x", mensch=True, ort=b"same-origin"):
        gesendet = []

        async def send(m):
            gesendet.append(m)

        async def receive():
            return {"type": "http.request", "body": b"", "more_body": False}

        asyncio.run(a.app({"type": "http", "path": pfad, "method": "GET", "query_string": query,
                           "headers": [(b"user-agent", ua), (b"x-forwarded-for", b"203.0.113.9")]
                           + ([(b"sec-fetch-user", b"?1"), (b"sec-fetch-site", ort)] if mensch else [])}, receive, send))
        return gesendet

    r = abruf("/mcp/k", b"z=verbinden&s=blog-rechnung-de")
    r2 = abruf("/mcp/k", b"z=verbinden&s=blog-rechnung-de", b"Googlebot", mensch=False)  # Crawler: weiterleiten, nicht zählen
    assert r2[0]["status"] == 302 and (b"location", b"/#connect") in r2[0]["headers"]
    abruf("/mcp/k", b"z=verbinden&s=start", ort=b"none")                          # direkter Abruf, z. B. Headless-Crawler
    assert r[0]["status"] == 302 and (b"location", b"/#connect") in r[0]["headers"]
    assert not any(k == b"set-cookie" for k, _ in r[0]["headers"])
    abruf("/mcp/k", b"z=verbinden&s=start")
    abruf("/mcp/k", b"z=verbinden&s=start", b"DutyKit-Pruefagent/1.0")          # eigene Prüfläufe zählen nicht
    for q in (b"z=https://boese.example&s=start", b"z=verbinden&s=../x", b""):   # keine offene Weiterleitung
        r = abruf("/mcp/k", q)
        assert r[0]["status"] == 302 and (b"location", b"/") in r[0]["headers"]
    import time
    tag = time.strftime("%Y-%m-%d", time.gmtime())
    roh = (tmp_path / "k.json").read_text()
    assert json.loads(roh) == {tag: {"blog-rechnung-de": 1, "start": 1}} and "203.0.113.9" not in roh
    h = json.loads(abruf("/health")[1]["body"])
    assert h["klicks"]["woche_aktuell"] == {"aufrufe": 2, "je_seite": {"blog-rechnung-de": 1, "start": 1}}
    assert tag in h["seiten"]["je_tag"] or h["seiten"]["je_tag"] == {}


def test_startseite_und_jeder_leitfaden_haben_genau_einen_naechsten_schritt():
    import re
    seiten = [s.HIER / "site" / "index.html"] + [p for p in (s.HIER / "site" / "blog").glob("*.html") if p.name != "index.html"]
    assert len(seiten) >= 8
    for p in seiten:
        t = p.read_text(encoding="utf-8")
        name = re.search(r"z\.gif\?s=([a-z0-9-]+)", t).group(1)
        assert t.count('class="next"') == 1 and t.count(f'href="/mcp/k?z=verbinden&amp;s={name}"') == 1, p
        assert "mailto:hallo@dutykit.dev" in t
    assert 'id="connect"' in (s.HIER / "site" / "index.html").read_text(encoding="utf-8")


def test_herkunft_nur_domain_und_kopierknopf_ohne_ip_und_cookie(tmp_path, monkeypatch):
    import asyncio
    import time
    import app as a
    monkeypatch.setattr(a, "HERKUNFT", str(tmp_path / "h.json"))
    monkeypatch.setattr(a, "KOPIEN", str(tmp_path / "c.json"))

    def abruf(pfad, query=b"", ua=b"x"):
        gesendet = []

        async def send(m):
            gesendet.append(m)

        async def receive():
            return {"type": "http.request", "body": b"", "more_body": False}

        asyncio.run(a.app({"type": "http", "path": pfad, "method": "GET", "query_string": query,
                           "headers": [(b"user-agent", ua), (b"x-forwarded-for", b"203.0.113.9")]}, receive, send))
        return gesendet

    r = abruf("/mcp/h", b"d=www.google.com")
    assert r[0]["status"] == 200 and not any(k == b"set-cookie" for k, _ in r[0]["headers"])
    abruf("/mcp/h", b"d=Google.com")
    abruf("/mcp/h", b"d=news.ycombinator.com")
    for q in (b"d=dutykit.dev", b"d=https://boese.example/pfad", b"d=localhost", b"d=a.b/../c", b""):
        abruf("/mcp/h", q)                                                    # eigene Domain, Pfade, Unsinn: keine Zählung
    abruf("/mcp/h", b"d=google.com", b"DutyKit-Pruefagent/1.0")              # eigene Prüfläufe zählen nicht
    abruf("/mcp/c", b"s=start")
    abruf("/mcp/c", b"s=../x")
    tag = time.strftime("%Y-%m-%d", time.gmtime())
    roh = (tmp_path / "h.json").read_text()
    assert json.loads(roh) == {tag: {"google.com": 2, "news.ycombinator.com": 1}} and "203.0.113.9" not in roh
    assert json.loads((tmp_path / "c.json").read_text()) == {tag: {"start": 1}}
    h = json.loads(abruf("/health")[1]["body"])
    assert h["herkunft"]["woche_aktuell"]["je_domain"] == {"google.com": 2, "news.ycombinator.com": 1}
    assert list(h["herkunft"]["woche_aktuell"]["je_domain"])[0] == "google.com"   # größte zuerst
    assert h["kopien"]["woche_aktuell"] == {"aufrufe": 1, "je_seite": {"start": 1}}


def test_jede_seite_laedt_das_eigene_skript_und_nur_dieses():
    import re
    js = (s.HIER / "site" / "dk.js").read_text(encoding="utf-8")
    assert "document.cookie" not in js and "localStorage" not in js and "http" not in js   # nur eigener Server
    for p in (s.HIER / "site").rglob("*.html"):
        t = p.read_text(encoding="utf-8")
        assert t.count('<script src="/dk.js" defer></script>') == 1, p
        fremd = [m for m in re.findall(r"<script\b([^>]*)>", t) if 'type="application/ld+json"' not in m and m.strip() != 'src="/dk.js" defer']
        assert fremd == [], p                                                 # keine Inline-Skripte, keine fremden Quellen
    assert (s.HIER / "site" / "index.html").read_text(encoding="utf-8").count("<pre data-copy>") == 3


def test_quellen_haben_quelle_abrufdatum_und_pruefsumme():
    """Abzüge unter quellen/ (Auftrag 09.12.2026, Punkt 4): je Text amtliche Quelle, Abrufdatum und SHA-256;
    liegt die Datei im Repo, muss ihre Prüfsumme stimmen."""
    import datetime
    import hashlib
    import pathlib
    wurzel = pathlib.Path(__file__).resolve().parent.parent
    q = json.loads((wurzel / "quellen" / "quellen.json").read_text())
    assert q["texte"]
    ids = set()
    for t in q["texte"]:
        assert t["id"] not in ids
        ids.add(t["id"])
        assert t["url"].startswith("https://") and t["herausgeber"] and t["titel"]
        datetime.date.fromisoformat(t["abgerufen"])
        assert len(t["sha256"]) == 64 and int(t["sha256"], 16) >= 0
        assert isinstance(t["verbindlich"], bool)
        assert t.get("nutzung"), "Nutzungsbedingungen fehlen"
        if t.get("datei_im_repo"):
            assert "kommerziell" in t["nutzung"] and "nicht kommerziell" not in t["nutzung"], t["id"]
            datei = wurzel / "quellen" / t["datei_im_repo"]
            assert hashlib.sha256(datei.read_bytes()).hexdigest() == t["sha256"]


def test_vorlagen_datei_ist_gueltig():
    import vorlagen_pruefen
    assert vorlagen_pruefen.pruefen() == []


def _vorlage():
    q = {"fundstelle": "§ 355 BGB", "url": "https://www.gesetze-im-internet.de/bgb/__355.html", "stuetzt": "Frist"}
    return {"id": "de-widerruf-kauf", "land": "DE", "sprache": "de", "titel": "Widerruf", "anliegen": ["widerruf", "kauf"],
            "fuer_wen": "Verbraucher", "nicht_fuer": ["Ladenkauf"], "form": "eindeutig", "frist": "14 Tage", "versand": ["E-Mail"],
            "mensch_noetig": "Freigabe", "vorher_klaeren": ["Wann geliefert?"], "text": "Bestellung {bestellnummer}",
            "felder": [{"name": "bestellnummer", "bedeutung": "Nummer", "pflicht": True}], "quellen": [q],
            "pruefstand": "zu_pruefen", "geprueft": "2026-12-30", "anmerkung": "offen"}


def _freigabe(tmp_path, monkeypatch, entwuerfe, vorlagen=()):
    import freigabe as f
    for n in ("ENTWUERFE", "VORLAGEN", "TESTFAELLE", "STOPP", "FEHLERBUCH"):
        monkeypatch.setattr(f, n, tmp_path / n)
    (tmp_path / "ENTWUERFE").write_text(json.dumps({"entwuerfe": entwuerfe}))
    (tmp_path / "VORLAGEN").write_text(json.dumps({"vorlagen": list(vorlagen)}))
    (tmp_path / "FEHLERBUCH").write_text("")
    return f


def test_freigabe_braucht_wortlaut(tmp_path, monkeypatch):
    f = _freigabe(tmp_path, monkeypatch, [_vorlage()])

    def gesperrt(q):
        raise OSError("nicht erreichbar")
    assert f.freigeben("de-widerruf-kauf", gesperrt)[0] is False and f.lies(f.VORLAGEN)["vorlagen"] == []
    assert f.freigeben("de-widerruf-kauf", lambda q: "a" * 64)[0] is True
    v = f.lies(f.VORLAGEN)["vorlagen"][0]
    assert v["pruefstand"] == "belegt" and v["quellen"][0]["sha256"] == "a" * 64 and "anmerkung" not in v
    assert f.lies(f.ENTWUERFE)["entwuerfe"] == []


def test_uebersehener_testfall_stoppt_alle_freigaben(tmp_path, monkeypatch):
    f = _freigabe(tmp_path, monkeypatch, [_vorlage(), _vorlage() | {"id": "de-zwei"}])
    f.testfall("de-widerruf-kauf")
    assert f.freigeben("de-widerruf-kauf", lambda q: "a" * 64)[0] is False
    assert f.STOPP.exists() and f.lies(f.VORLAGEN)["vorlagen"] == []
    assert f.freigeben("de-zwei", lambda q: "a" * 64)[0] is False


def test_erkannter_testfall_verschwindet(tmp_path, monkeypatch):
    f = _freigabe(tmp_path, monkeypatch, [_vorlage()])
    f.testfall("de-widerruf-kauf")
    f.ablehnen("de-widerruf-kauf", "Frist falsch")
    assert not f.STOPP.exists() and f.lies(f.ENTWUERFE)["entwuerfe"] == [] and "Testfall erkannt" in f.FEHLERBUCH.read_text()


def test_zweimal_abgelehnt_geht_an_inhaber(tmp_path, monkeypatch):
    f = _freigabe(tmp_path, monkeypatch, [_vorlage()])
    f.ablehnen("de-widerruf-kauf", "Frist fehlt")
    assert f.lies(f.ENTWUERFE)["entwuerfe"][0]["pruefstand"] == "abgelehnt"
    assert f.freigeben("de-widerruf-kauf", lambda q: "a" * 64)[0] is False
    f.ablehnen("de-widerruf-kauf", "Frist fehlt noch")
    assert f.lies(f.ENTWUERFE)["entwuerfe"][0]["pruefstand"] == "inhaber"


def test_geaenderte_quelle_sperrt_vorlage(tmp_path, monkeypatch):
    v = _vorlage() | {"pruefstand": "belegt"}
    v["quellen"][0]["sha256"] = "a" * 64
    f = _freigabe(tmp_path, monkeypatch, [], [v])

    def aus(q):
        raise OSError("weg")
    assert f.abgleich(aus)["nicht_pruefbar"] and f.lies(f.VORLAGEN)["vorlagen"][0]["pruefstand"] == "belegt"
    assert f.abgleich(lambda q: "b" * 64)["gesperrt"] == ["de-widerruf-kauf"]
    assert f.lies(f.VORLAGEN)["vorlagen"][0]["pruefstand"] == "gesperrt"


def test_vorlagen_nur_belegte_werden_ausgeliefert(monkeypatch):
    from datetime import date
    import vorlagen_pruefen
    offen = _vorlage() | {"pruefstand": "zu_pruefen"}
    monkeypatch.setattr(s, "VORLAGEN", [offen])
    assert s.vorlagen_suchen("widerruf")["treffer"] == [] and s.vorlagen_suchen()["gesperrt"] == 1
    assert "fehler" in s.vorlage_holen("de-widerruf-kauf")
    belegt = offen | {"pruefstand": "belegt", "geprueft": date.today().isoformat()}
    monkeypatch.setattr(s, "VORLAGEN", [belegt])
    assert [t["id"] for t in s.vorlagen_suchen("Kauf widerrufen", "de")["treffer"]] == ["de-widerruf-kauf"]
    assert s.vorlagen_suchen("widerruf", "LU")["treffer"] == [] and s.vorlagen_suchen("steuererklärung")["treffer"] == []
    assert "{bestellnummer}" in s.vorlage_holen("DE-Widerruf-Kauf")["text"]
    monkeypatch.setattr(s, "VORLAGEN", [belegt | {"geprueft": "2020-01-01"}])  # veraltet: nicht mehr ausliefern
    assert "fehler" in s.vorlage_holen("de-widerruf-kauf")
    ohne = belegt | {"quellen": [{k: v for k, v in q.items() if k != "sha256"} for q in belegt["quellen"]]}
    assert any("Prüfsumme" in f for f in vorlagen_pruefen.pruefen([ohne]))
