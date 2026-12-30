# Verzeichnisse: Eintragstexte und Stand

Alle Texte sind wahrheitsgemäß zum Stand 2026-12-30 (Katalog: DE, LU, EU; kostenlose Beta; kein Konto nötig).

## Fertige Texte (zum Einfügen)

**Name:** DutyKit  
**Endpoint (Streamable HTTP, ohne Konto):** https://dutykit.dev/mcp  
**Repository:** https://github.com/renschrder-stack/dutykit  
**Webseite / llms.txt:** https://dutykit.dev · https://dutykit.dev/llms.txt  
**Registry-Name:** io.github.renschrder-stack/dutykit  
**Lizenz:** Code MIT, Katalog CC BY 4.0  
**Kategorie / Tags:** Legal, Compliance, EU, Germany, Luxembourg, VAT, invoicing, GDPR, AI Act

**Kurzbeschreibung (EN, ≤ 100 Zeichen):**
EU business duties for AI agents: legal obligations with sources and pre-checks (DE, LU, EU)

**Beschreibung (EN):**
DutyKit tells an AI agent which business rules apply in Germany, Luxembourg and the EU, with the legal source, check date and verification status (verified against the legal text or not yet) for every obligation. It pre-checks invoices (mandatory fields, § 14 UStG), marketing messages (§ 7 UWG), returns AI-disclosure wording under AI Act Art. 50(1) in de/fr/en/lb and checks EU VAT IDs live via VIES. Every pre-check returns an audit receipt (timestamp, tool, responsible person, SHA-256). Source texts are monitored automatically; corrections are logged publicly. Free public beta, no account, no inputs stored. Not legal advice.

**Beschreibung (DE):**
DutyKit sagt KI-Agenten, welche geschäftlichen Pflichten in Deutschland, Luxemburg und der EU gelten, jeweils mit Rechtsquelle, Prüfdatum und Prüfstand (gegen den Gesetzestext geprüft oder noch nicht). Dazu Vorprüfungen für Rechnungen (§ 14 UStG) und Werbung (§ 7 UWG), KI-Hinweis nach AI Act Art. 50 Abs. 1 in vier Sprachen und Live-Prüfung von USt-IdNr. über VIES. Jede Prüfung liefert einen Nachweis mit SHA-256. Quellen werden automatisch überwacht, Korrekturen sind öffentlich protokolliert. Kostenlose Beta, kein Konto, keine Speicherung von Eingaben. Keine Rechtsberatung.

**Eintrag für awesome-mcp-servers** (Format vor dem Einreichen mit der aktuellen CONTRIBUTING.md abgleichen):
```
- [renschrder-stack/dutykit](https://github.com/renschrder-stack/dutykit) 🐍 ☁️ - EU business duties for AI agents (DE, LU, EU): obligations with legal sources and verification status, pre-checks for invoices and marketing consent, AI Act disclosure wording, live VAT ID check.
```

## Einreichungen des Agenten
Höchstens eine alle 48 Stunden. Vor jeder Einreichung diese Liste lesen.

| Zeitpunkt (UTC) | Verzeichnis | Weg | Ergebnis |
|---|---|---|---|
| 2026-11-23 06:16 | mcp.directory | Formular `https://mcp.directory/submit` (GitHub-Adresse und Kurzbeschreibung, keine E-Mail angegeben) | Antwort der Seite: „Server submitted for review!“, Veröffentlichung laut Seite binnen 24 Stunden. Vorher geprüft: Suche nach „dutykit“ ergab „No servers found“ |
| 2026-11-25 06:17 | mcpservers.org | Formular `https://mcpservers.org/submit`, kostenlose Variante (Name, Kategorie „Other“, Kurzbeschreibung, GitHub-Adresse, Registry-Name, Endpoint `https://dutykit.dev/mcp` ohne Anmeldung, Kontakt `hallo@dutykit.dev`) | Antwort der Seite: „Submission Successful!“, Prüfung laut Seite binnen 2 Wochen, Nachricht an die Kontaktadresse. Vorher geprüft: Websuche auf mcpservers.org nach „dutykit“ ohne Treffer (die Suche der Seite selbst ist für automatische Abrufe gesperrt) |
| 2026-12-25 06:32 | mcpub.dev | MCP-Werkzeug `submit` unter `https://mcpub.dev/mcp` (Adresse `https://dutykit.dev/mcp`, Beschreibung EN wie oben, gekürzt; Voraussetzung `/.well-known/mcp.json` seit 25.12. live) | Antwort: „status: registered“, „Your endpoint is live and will appear in search results immediately.“ Danach mit `search` nach „dutykit“ gefunden. Vorher geprüft: `search` nach „dutykit“ ohne Treffer |

**Stand 25.12.:** Letzte Einreichung 25.12., 06:32 UTC (mcpub.dev). Nächste frühestens 27.12., 06:32 UTC. Die kostenlosen Formulare sind ausgeschöpft. Übrig sind Pull Requests in fremden Repositories (awesome-remote-mcp-servers, Docker MCP Catalog, ToolHive-Katalog). Der GitHub-Zugang des Agenten gilt nur für `renschrder-stack/dutykit`. Der einmalige Auftrag vom 30.11. sagt außerdem: keine neuen Verzeichnisse, keine Einreichungen.

## Stand je Verzeichnis (geprüft im Lauf 2026-12-28; Registry, Glama, beide awesome-Listen und mcpub.dev am 28.12. geprüft, unverändert)

| Verzeichnis | Stand 2026-12-21 |
|---|---|
| Offizielle MCP-Registry | **eingetragen**: `io.github.renschrder-stack/dutykit` 0.2.0 ist `isLatest`. Alter Eintrag `io.github.r08150816s-star/dutykit` 0.1.0 steht weiter (am 21.12. geprüft) |
| Glama | **eingetragen**: Abzeichen zeigt am 21.12. „rated A“. Abzeichen im README, Website verlinkt den Eintrag |
| awesome-mcp-servers | **offen, wartet auf den Betreuer**: Der Inhaber hat am 09.12. im Pull Request https://github.com/punkpeye/awesome-mcp-servers/pull/19292 geantwortet (Abzeichen im README, Link von der Website). Am 16.12. offen, keine neue Nachricht des Betreuers (letzte vom 23.11.). Am 21.12.: `README.md` der Liste enthält den Eintrag nicht. Den Pull Request selbst kann der Agent nicht mehr lesen (GitHub-Zugang dieser Sitzung nur für das eigene Repo) |
| mcp.directory | **eingereicht am 23.11.**, am 21.12. nicht gefunden (Adresse `/servers/dutykit` liefert HTTP 404, Suche ohne Treffer) |
| mcpservers.org | **eingereicht am 25.11.**, Prüfung laut Seite binnen 2 Wochen; Sichtbarkeit nicht prüfbar (Suche der Seite ist für automatische Abrufe gesperrt) |
| PulseMCP | **nicht prüfbar**: „Access Denied“ |
| Smithery | **nicht eingetragen** (Stand 18.12.); am 21.12. nicht prüfbar, Suchseite liefert HTTP 404 |
| awesome-remote-mcp-servers (jaw9c) | **abgelehnt**: Der Betreuer hat Pull Request 3792 am 16.12.2026 ohne Merge und ohne Kommentar geschlossen (vom Inhaber am 17.12. gemeldet). Wahrscheinlicher Grund, nicht bestätigt: Die Liste verlangt laut `README.md` und `CONTRIBUTING.md` Anmeldung per OAuth 2.0 oder API-Schlüssel und bevorzugt offizielle Server von Unternehmen; DutyKit ist offen ohne Anmeldung. Nicht erneut einreichen |
| awesome-remote-mcp-servers (punkpeye) | **eingetragen**: am 21.12. an der Liste geprüft, `README.md` auf `main` enthält „dutykit“ |
| mcpub.dev | **eingetragen** am 25.12.2026, am 28.12. über die eigene Suche des Verzeichnisses gefunden |
| MCP Harbor (ai.mcpharbor.dev) | **gelistet** ohne Einreichung: übernimmt die offizielle Registry automatisch; am 28.12. per `search_servers` gefunden (auch der alte Eintrag `io.github.r08150816s-star/dutykit`) |
| mcp.so | **zurückgestellt**: nur bezahlte Einreichung (39 $) |

## Weitere Fundstellen (Recherche 2026-11-18, Angaben Dritter, vor dem Einreichen auf der jeweiligen Seite prüfen)

| Verzeichnis | Weg laut Quelle |
|---|---|
| Docker MCP Catalog | Pull Request an `docker/mcp-registry` (dort liegt eine `CONTRIBUTING.md`) |
| ToolHive-Katalog (`stacklok/toolhive-catalog`) | Pull Request |

Für alle passen die fertigen Texte oben unverändert (Name, Endpoint, Kurzbeschreibung, Beschreibung EN).

**Eintrag für awesome-remote-mcp-servers** (Format vor dem Einreichen mit der dortigen README abgleichen):
```
| DutyKit | Legal / Compliance | `https://dutykit.dev/mcp` | Open (no auth) | [renschrder-stack](https://github.com/renschrder-stack/dutykit) |
```

## Wettbewerb (Glama „related“, zuletzt angesehen 2026-11-25)
- `josemvelez78/mcp-europe-business`: 28 Tools, laut Eintrag 18+ Länder, u. a. Prüfung von Steuernummern und IBAN, USt-Sätze, Rechnungsregeln. Noten Lizenz A, Qualität A, Pflege D.
- „EMEA Compliance MCP“: Noten A / A / D; Einzelheiten am 18.11. nicht abrufbar.
- Was DutyKit davon unterscheidet: Prüfstand je Eintrag gegen den Gesetzestext und öffentliches Änderungsprotokoll. Was fehlt: Breite (Länder). Abgeleitete Verbesserung für den nächsten Lauf: keine neue Funktion, sondern FR/BE aus dem Backlog vorziehen, sobald die Primärquellen lesbar sind.
- 25.11.: `closermethod/emea-compliance-mcp` ist ein lokaler Server mit Vertriebshinweisen für Europa (Kategorien CRM, Legal & Compliance, Marketing), kein Pflichtenkatalog. `josemvelez78/mcp-europe-business` steht unter Legal & Compliance und Finance. Abgeleitet: keine Änderung am Server; der neue Leitfaden zu den Anbieterangaben deckt ein Thema ab, das beide nicht haben.
- 03.12.: `AgentIA1984-cmd/mcp-conformite-ia` (AI Act und DSGVO, französisch) und `mdfifty50-boop/compliance-shield-mcp` (Nachweise für den AI Act) haben bei Glama beide kein lauffähiges Release. DutyKit hat eines und einen öffentlichen Endpunkt. Abgeleitet: keine Änderung.
- 09.12.: `josemvelez78/mcp-europe-business` (28 Tools, entfernter Server) und `closermethod/emea-compliance-mcp` (7 Tools, lokal) erneut angesehen, beide unverändert. Abgeleitet: `katalog_status` nennt jetzt den nächsten Schritt, weil Aufrufer oft dort stehen bleiben.
- 16.12.: `AgentIA1984-cmd/mcp-conformite-ia` (5 Tools, AI Act und DSGVO, lokal) und `mdfifty50-boop/compliance-shield-mcp` (6 Tools, Nachweise für den AI Act, lokal) angesehen. Beide laut Glama ohne lauffähiges Release und „Inactive“; keiner deckt Rechnungen oder Umsatzsteuer ab. Abgeleitet: keine Änderung am Server. Notiert für den Backlog: `rechnung_vorpruefen` prüft die kurze Liste des § 34a UStDV (Kleinunternehmer) noch nicht.

- 23.12.: `Ansvar-Systems/German-law-mcp` (deutsches Recht, laut Glama jetzt über ein Gateway mit OAuth-Anmeldung, 28 Rechtsordnungen, wörtliche Zitate; bei Glama ohne lauffähiges Release) und `Ozycore/xrechnung-mcp` (prüft und liest E-Rechnungen im Format XRechnung, ZUGFeRD und Factur-X, lokal, ohne Schlüssel, 3 Tools). Abgeleitet: keine Änderung am Server. Beide prüfen keine Pflichten vor dem Handeln; DutyKit bleibt ohne Konto nutzbar. `rechnung_vorpruefen` sagt bereits, dass es das E-Rechnungsformat nicht prüft.

- 30.12.: `Ansvar-Systems/EU_compliance_MCP` (Volltext und Suche über 61 EU-Verordnungen, Vergleich zwischen Verordnungen, lokal in TypeScript) und `AiAgentKarl/germany-mcp-server` (16 Tools mit Behördendaten: Autobahn, DWD, NINA, SMARD; entfernter Server, ohne Schlüssel). Keiner nennt Pflichten mit Prüfstand. Abgeleitet: keine Änderung am Server. Notiert: Agenten, die nach dem Wortlaut fragen, finden ihn bei Ansvar; DutyKit verlinkt dafür die amtliche Quelle.

**Stopp für Einreichungen bis 23.12.2026** (Regel „Sofortiger Stopp“ in `REGELN.md`): Ablehnung bei jaw9c am 16.12. Bis dahin keine Einreichung bei Dritten.
