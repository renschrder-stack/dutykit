# DutyKit: Stand

Stand: 2026-12-30. Der Agent schreibt diese Seite bei jedem Lauf neu. Kurze Sätze, keine Erklärungen.

## Läuft allein
| Was | Wer | Wann |
|---|---|---|
| Server aktualisieren | Server | alle 10 Minuten |
| Tests bei jeder Änderung | GitHub | sofort |
| Registry-Eintrag | GitHub | bei neuer Version |
| GitHub-Release, Glama baut neu | GitHub, Glama | bei neuer Version |
| Server prüfen, Fehler beheben | Agent | Mo, Mi, Fr |
| Bei Verzeichnissen einreichen | Agent | höchstens alle 48 Stunden |
| Verzeichnisse prüfen | Agent | Mo, Mi, Fr |
| Katalog pflegen | Agent | montags |
| Neue Seite, Verlinkung, Auswertung | Agent | mittwochs |
| Weiterentwickeln | Agent | freitags |
| LinkedIn-Beitrag zu DutyKit | Auftrag „LinkedIn-Post PontoIt“ (Repo pontoit-betrieb) | donnerstags, eingeplant für 11:47 |
| Wochenbericht mailen | Agent | montags |

## Läuft nicht allein
| Was | Warum |
|---|---|
| Bezahlung einschalten | wartet auf die Genehmigung in Luxemburg |
| Anmeldungen mit Code per Mail | Code geht an den Inhaber |
| Alles, was Geld kostet | nur der Inhaber |

## Zahlen
Abgerufen am 30.12.2026, 06:14 UTC.
- Aufrufe 24.–30.12.: 45 ohne Prüfsonden. Je Werkzeug: katalog_status 15, rechnung_vorpruefen 8, ki_hinweis 5, pflichten 5, vat_pruefen 5, werbung_vorpruefen 4, angebot 3.
- Prüfsonden: 20.
- Unterschiedliche Aufrufer je Tag: 24.12.: 3, 25.12.: 2, 26.12.: 3, 27.12.: 2, 28.12.: 3, 29.12.: 4.
- Seitenaufrufe 24.–30.12.: 185. Leitfaden Widerrufsbutton 70, Startseite 38, Leitfaden 30-Tage-Preis 15.
- Klicks auf den nächsten Schritt: 33. Herkunft nach Domain: 1 (aocr.org). Kopierknopf: 0.
- Katalog: 26 von 26 Einträgen belegt.
- Quellenabgleich 29.12. (neuer Ablauf): 26 unverändert (6 über Cellar, 10 über das Bundesportal), 1 Abweichung geklärt (§ 14 UStG, nur Abs. 7 geändert), 10 nicht prüfbar.
- Server: gesund. Tests: 44 bestanden.

## Verzeichnisse
- Offizielle MCP-Registry: eingetragen (0.2.0), am 30.12. geprüft.
- Glama: eingetragen, Note A, am 30.12. geprüft.
- awesome-remote-mcp-servers (punkpeye): eingetragen, am 30.12. geprüft.
- mcpub.dev: eingetragen seit 25.12., am 30.12. geprüft.
- MCP Harbor: gelistet, automatisch aus der Registry, am 28.12. gefunden.
- awesome-mcp-servers: offen. Pull Request 19292; die Liste enthält den Eintrag am 30.12. nicht.
- awesome-remote-mcp-servers (jaw9c): abgelehnt am 16.12. Nicht erneut einreichen.
- mcp.directory: am 23.11. eingereicht, am 21.12. nicht gefunden.
- mcpservers.org: am 25.11. eingereicht, Sichtbarkeit nicht prüfbar.
- PulseMCP: nicht prüfbar.
- Smithery: nicht eingetragen; am 21.12. nicht prüfbar.
- mcp.so: nicht möglich ohne Geld (39 $).

## Zuletzt erledigt
Lauf vom 30.12.2026:
- Server geprüft: Startseite, `/health`, `tools/list` (7 Werkzeuge), `katalog_status`, `pflichten`, `rechnung_vorpruefen` ohne Fehler.
- Neuer Leitfaden: Franchise-Regelung Luxemburg und Rechnungsvermerk nach Art. 57bis Loi TVA, am Journal officiel geprüft (Prüfsumme unverändert). Eingetragen in Blog, Startseite, Sitemap, `llms.txt`; verlinkt vom Leitfaden zur Kleinunternehmer-Rechnung und vom Leitfaden zur Anbieterkennzeichnung.
- Auswertung: `rechnung_vorpruefen` ist das zweithäufigste Werkzeug (8). Für andere Länder als DE nennt es jetzt den nächsten Schritt (`pflichten` für das Land) und für Luxemburg den Rechnungsvermerk der Franchise. Test erweitert.
- Wettbewerb: `Ansvar-Systems/EU_compliance_MCP` und `AiAgentKarl/germany-mcp-server` angesehen. Keine Änderung.
- Am 29.12. auf Wunsch des Inhabers: Quellenabgleich umgebaut (EU über Cellar, Ersatz über das Bundesportal).

## Nicht geschafft
- Prüfsumme § 14 UStG neu setzen (nur Abs. 4): nicht möglich, gesetze-im-internet.de von hier nicht erreichbar (Proxy: „tunnel closed“).
- Einreichung: keine. Keinen weiteren kostenlosen Weg ohne fremdes Repository gefunden.
- BMF-Regel zur E-Rechnung: nicht erneut versucht.

## Braucht Sie
- Weiterhin offen seit KW 50: Bitte die Absätze zur Zählung auf https://dutykit.dev/datenschutz.html lesen (Aufrufer unter „Freistufe“, Klickzähler).
