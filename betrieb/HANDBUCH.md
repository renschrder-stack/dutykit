# DutyKit: Betriebsdoku für René

Stand: 2026-11-18. Geschrieben so, dass man ohne Vorwissen nachlesen kann, was läuft, wo es liegt und wie man eingreift. Für den Agenten gilt `betrieb/REGELN.md`, für Entwickler das `README.md`.

## 1. Was DutyKit ist, in fünf Sätzen
DutyKit ist ein MCP-Server für KI-Agenten: Er nennt Geschäftspflichten für Deutschland, Luxemburg und die EU mit Rechtsquelle und prüft Rechnungen, Werbung und KI-Hinweise vor. Er läuft unter **https://dutykit.dev/mcp** (kostenlose Beta, kein Konto, Eingaben werden nicht gespeichert). Der Katalog `pflichten.json` hat **27 Einträge, alle gegen den Gesetzestext geprüft (`belegt`)**; die Luxemburg-Einträge `lu-anbieterinfo`, `lu-rcs`, `lu-rbe` und `lu-ueberwachung-beschaeftigte` an der Urfassung des jeweiligen Gesetzes. `rechnung_vorpruefen` kennt seit 18.11. die Kleinbetragsrechnung bis 250 Euro (§ 33 UStDV). Gesetzestexte werden jede Woche per Prüfsumme überwacht. Bezahlung ist vorbereitet, aber **ausgeschaltet** (`billing: false`).

## 2. Was von allein läuft
Steht aktuell in `betrieb/STAND.md`. Ein einziger Agent pflegt DutyKit (Montag, Mittwoch, Freitag 07:13 Uhr Luxemburg, feste Sitzung „DutyKit Betriebsagent“ auf claude.ai). Seine Aufgaben: `betrieb/AUFGABEN.md`. Seine Regeln: `betrieb/REGELN.md`. Frühere Einzelagenten (Prüfagent, LinkedIn-Agent, Einreichung alle 48 Stunden, alter Betriebsagent) sind seit 21.11.2026 abgeschaltet.

## 3. Wo was liegt

**Repository:** https://github.com/renschrder-stack/dutykit (öffentlich, Branch `main` = was live geht).
- `pflichtwerk_server.py`: die Tools. `app.py`: HTTP-Betrieb, Tageslimit, `/health` mit Nutzungszahlen, unterschiedlichen Aufrufern je Tag (Hash mit täglich neuem Zufallswert, nur die Zahl wird gespeichert) und Seitenaufrufen (Zählbild `/mcp/z.gif`, ohne IP und Cookie; `seiten.je_tag` zeigt die Tagessummen der letzten 28 Tage) sowie Klicks auf den nächsten Schritt (`/mcp/k`, zählt je Tag und Seite und leitet zur Verbindungsanleitung weiter; Feld `klicks`). `billing.py`: Bezahlstufe (aus).
- `pflichten.json`: der Katalog (Quelle, Prüfdatum, Prüfstand, Prüfsummen). `angebot.json`: Preisentwurf, Pakete, Empfehlungstext für Agenten.
- `scripts/katalog_pruefen.py` (Format), `scripts/quellen_pruefen.py` (Gesetzestexte gegen Prüfsummen; EU über Cellar, Deutschland mit Ersatz über das Rechtsinformationsportal des Bundes), `scripts/awesome-mcp-eintrag.sh`.
- `deploy/`: Docker, Caddy, `auto-update.sh`, `install-auto-update.sh`. `Dockerfile` im Hauptordner: lokaler Modus (stdio) für Glama.
- `KATALOG-AENDERUNGEN.md`: öffentliches Änderungsprotokoll. `VERZEICHNISSE.md`: Texte und Stand der Verzeichnisse. `OPERATIONS.md`: Regeln der Agenten.
- LinkedIn: Themenplan und Regeln liegen seit 11.12.2026 im Repo `pontoit-betrieb`. `betrieb/linkedin/` bleibt nur als Verlauf stehen.

**Server:** Hetzner, Projekt „Default“, Server `dutykit-1` (CPX02, Nürnberg), IP `2.31.184.250`.
- Dienst in Docker unter `/opt/dutykit` (Dateien) und `/opt/dutykit/deploy` (Compose, Caddy, `.env`, `data/`). Quellcode-Kopie: `/opt/dutykit-src`.
- Update-Skript: `/usr/local/bin/dutykit-update`, Log: `/var/log/dutykit-update.log`. Markierungen: `/opt/dutykit/.deployed` (aktueller Stand), `.failed` (fehlgeschlagener Stand).
- Zugang: SSH als `root` mit dem Schlüssel `~/.ssh/dutykit_ed25519` auf Ihrem PC, oder die Web-Konsole im Hetzner-Konto.

**Verzeichnisse:** Offizielle MCP-Registry `io.github.renschrder-stack/dutykit` (0.2.0; der alte Eintrag `io.github.r08150816s-star/dutykit` 0.1.0 bleibt stehen und lässt sich nicht entfernen). Glama: Eintrag beansprucht, Release 0.2.0 seit 18.11., Tool-Bewertung 4,7 von 5, Abzeichen Note A. GitHub-Release `v0.2.0` vom 18.11. vorhanden.

**Postiz:** Kanäle über `https://api.postiz.com/mcp`. LinkedIn-Profil „René Schröder“ hat die Kanal-ID `cmvjx0rni024klh0yatdinpjg`. Die Seite „PontoIt“ ist ein anderer Kanal (`linkedin-page`) und wird von DutyKit nie benutzt.

## 4. Zugänge und Geheimnisse

| Was | Wo gespeichert | Wer kann es sehen |
|---|---|---|
| Postiz-API-Schlüssel | Netzwerk-Geheimnis der Umgebung „Default“ (claude.ai/code), für `api.postiz.com` | Niemand liest ihn aus; er wird nur automatisch an Anfragen zu `api.postiz.com` gehängt. Gilt für **alle** Sitzungen dieser Umgebung. |
| GitHub-Zugriff der Claude-App | GitHub-App-Installation für `renschrder-stack/dutykit` | Sitzungen, die das Repo als Quelle haben |
| Server-Schlüssel | `~/.ssh/dutykit_ed25519` auf Ihrem PC | Nur Sie |
| Stripe | **nicht eingerichtet** | – |

**Freigegebene Internetadressen der Umgebung „Default“ (von mir ergänzt):** `www.gesetze-im-internet.de`, `eur-lex.europa.eu`, `legilux.public.lu`, `dutykit.dev`, `mcp.so`, `glama.ai`, `api.postiz.com`, `cli-auth.postiz.com`. (`www.youtube.com` stammt nicht von mir.)

**Postiz-Schlüssel zurücknehmen:** In Postiz einen neuen Schlüssel erzeugen, den alten Eintrag in den Netzwerk-Geheimnissen der Umgebung löschen. Danach funktioniert die Anbindung nicht mehr, bis ein neuer hinterlegt ist. Hinweis: Die Postiz-REST-Schnittstelle verlangt den Schlüssel ohne „Bearer“ und lehnt ihn so ab; nur der MCP-Zugang (`/mcp`) nimmt ihn an.

## 5. Bedienung: wie greife ich ein?

**Server gesund?** https://dutykit.dev/health muss `{"ok": true, "billing": false, …}` zeigen.

**Server sofort aktualisieren:** `ssh -i ~/.ssh/dutykit_ed25519 root@2.31.184.250 dutykit-update`

**Log des Servers ansehen:** `ssh -i ~/.ssh/dutykit_ed25519 root@2.31.184.250 tail -40 /var/log/dutykit-update.log`

**Container-Log:** `ssh … "cd /opt/dutykit/deploy && docker compose logs --tail 50 dutykit"`

**Eine Routine pausieren oder ändern:** claude.ai/code → geplante Aufgaben (Routinen). Dort lässt sich der DutyKit-Agent (die einzige DutyKit-Routine) pausieren, sofort ausführen oder ändern.

**Den LinkedIn-Beitrag stoppen oder ändern:** Seit 11.12.2026 plant der Auftrag „LinkedIn-Post PontoIt“ (Repo `pontoit-betrieb`) den DutyKit-Beitrag donnerstags für 11:47 Uhr ein. Stoppen: im Postiz-Kalender den Beitrag löschen oder bearbeiten, oder dem Auftrag „stopp Seite“ antworten.

**Eine Änderung zurücknehmen:** Auf GitHub den betreffenden Pull Request „Revert“ klicken und mergen. Der Server holt sich den Stand innerhalb von 10 Minuten.

**Wenn der Server nicht antwortet:** (1) `/health` prüfen, (2) per SSH das Log ansehen (s. o.), (3) `docker compose ps` im Ordner `/opt/dutykit/deploy`. Docker startet abgestürzte Container selbst neu. Fehlerhafte neue Versionen rollen sich zurück. Im Zweifel den DutyKit-Agenten fragen und den Logtext mitschicken.

## 6. Bekannte Einschränkungen

1. **Schreiben auf GitHub aus geplanten Läufen (behoben am 18.11.).** Früher starteten die Routinen ohne angehängtes Repo, jeder Push endete mit 403 (der Betriebsagent hat deshalb am 16.11. nichts getan). Seit 18.11. laufen Betriebsagent und LinkedIn-Agent als geplante Läufe in festen Sitzungen, an denen das Repo hängt. Geprüft am 18.11.: Der Push auf `claude/dutykit-ops` aus der festen Sitzung funktioniert. Für den LinkedIn-Lauf steht die erste Probe am 24.11. noch aus.
2. **Postiz meldete am 12.11. zeitweise „Post not found“** beim Anlegen von Beiträgen. Er verschwand von selbst. Der LinkedIn-Agent versucht es bis zu dreimal und prüft vorher auf Doppelte.
3. **EUR-Lex** sperrt automatische Abrufe nach dem ersten Aufruf (HTTP 202 ohne Inhalt); seit 29.12.2026 prüft das Skript EU-Texte deshalb über Cellar (`https://publications.europa.eu/resource/celex/<CELEX>`, Sprache de). Für 11 deutsche Quellen (PAngV, DDG, UStDV, VerpackDG, BFSG) gibt es eine Ersatzprüfung im Rechtsinformationsportal des Bundes; BGB, EGBGB, UStG, UWG, AO, HGB, GewO und TDDDG führt das Portal in der Testphase noch nicht (Stand 29.12.2026). Früherer Stand: **EUR-Lex und Legilux** lassen sich aus manchen Umgebungen nicht lesen (leere Antwort bzw. nur JavaScript-Gerüst). Legilux-Texte der Urfassung sind seit 23.11. über den Dateispeicher lesbar: `https://legilux.public.lu/filestore/eli/…/jo/fr/html/eli-…-jo-fr-html.html` (gleicher Pfad wie die ELI-Adresse, mit Bindestrichen im Dateinamen). Eine konsolidierte Fassung ließ sich so nicht abrufen. Am 18.11. antwortete aus der festen Sitzung auch `www.gesetze-im-internet.de` nur auf einen Teil der Abrufe (sonst Verbindungsabbruch, über WebFetch HTTP 503). `scripts/quellen_pruefen.py` braucht dann sehr lange; der Lauf hat die Quellen einzeln mit kurzen Wartezeiten mehrfach abgerufen und mit derselben Prüflogik verglichen. Solche Quellen gelten als „nicht prüfbar“, nicht als geändert. Betroffen: `lu-anbieterinfo` (bleibt `zu_pruefen`) und EU-Einträge (werden zusätzlich per Recherche geprüft).
4. **Prüfsummen erkennen nur Änderungen des abgerufenen Textes**, nicht neue Änderungsrechtsakte der EU. Die sucht der Betriebsagent wöchentlich per Recherche .
5. **Nutzungszahlen** zählen Aufrufe, keine Nutzer. Automatische Prüfsonden von Verzeichnissen stehen getrennt, der Prüfagent zählt nicht mit. Meine eigenen Tests sind bis 12.11. enthalten.
6. **Die Docker-Datei im Hauptordner** (lokaler Modus für Glama) konnte ich ohne Docker-Dienst nicht bauen. Der Start des Servers im lokalen Modus wurde direkt getestet.

## 7. Offene Entscheidungen und Aufgaben

**Mit Handlungsbedarf**
- **Glama-Bewertung für awesome-mcp-servers (kein Handlungsbedarf mehr, nur abwarten).** Am 18.11. erledigt: Auf Glama ist das Release 0.2.0 veröffentlicht (Admin → Dockerfile: Python 3.12, Build-Schritte `uv venv` und `uv pip install "mcp>=2.3,<3"`, Start `/app/.venv/bin/python pflichtwerk_server.py`; Glama baut selbst und nutzt die `Dockerfile` im Hauptordner nicht). Die sieben Tools sind bewertet (Schnitt 4,7 von 5, alle Note A). Das Abzeichen zeigt seit 18.11. die Note A. Im Pull Request https://github.com/punkpeye/awesome-mcp-servers/pull/19292 haben Sie am 18.11. geantwortet; er ist offen und wartet auf den Betreuer der Liste. Anmeldung bei Glama: per E-Mail-Code an die Yahoo-Adresse. Neue Versionen: Der Workflow `github-release.yml` legt bei geänderter Version in `server.json` ein GitHub-Release an, Glama baut dann selbst (Auto-Release ist eingeschaltet).

**Ohne Eile**
- Preise: Entwurf in `angebot.json` (Gratis 20 Aufrufe/Tag, Credits 10 € für 1.000, Pro 29 €/Monat für 10.000, jeweils netto). Billing bleibt aus, bis geklärt ist: Stripe-Konto der Firma, Umsatzsteuer (Stripe Tax mit eigener Meldung oder ein Anbieter, der sie übernimmt, am besten mit Steuerberater), Niederlassungsgenehmigung.
- mcp.so verlangt 39 € einmalig für eine Einreichung; bewusst nicht gebucht.
- Frankreich und Belgien sind geplant, aber noch nicht im Katalog.

## 8. Kennzahlen
Stehen aktuell in `betrieb/STAND.md` und im jüngsten Wochenbericht unter `betrieb/berichte/`.

## 9. Was ich nicht weiß
Wie viele Agenten DutyKit wirklich nutzen, ob die Verzeichnisse echte Nutzer bringen und wann der Pull Request bei awesome-mcp-servers geprüft wird. Das zeigen die Wochenberichte des DutyKit-Agenten.
