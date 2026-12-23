# DutyKit: Stand

Stand: 2026-12-23. Der Agent schreibt diese Seite bei jedem Lauf neu. Kurze Sätze, keine Erklärungen.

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
Abgerufen am 23.12.2026, 06:16 UTC.
- Aufrufe 17.–23.12.: 9 ohne Prüfsonden (katalog_status 8, angebot 1). Vorwoche: −71 %.
- Prüfsonden: 28.
- Unterschiedliche Aufrufer je Tag: 19.12.: 1, 20.12.: 1, 21.12.: 2, 22.12.: 1.
- Seitenaufrufe 17.–23.12.: 103. Meistgelesen: Startseite 28, Leitfaden 30-Tage-Preis 14.
- Klicks auf den nächsten Schritt je Tag: 21.12.: 25, 22.12.: 8, 23.12.: 3. Seit 21.12. ohne Crawler, ab heute zusätzlich nur von eigenen Seiten aus.
- Herkunft nach Domain: 0. Kopierknopf: 0. Mit einem Browser geprüft: Das Skript meldet die Herkunft und zeigt den Knopf. Es gab bisher keinen Besucher mit Skript, der über einen Link von außen kam.
- Katalog: 26 von 26 Einträgen belegt.
- Quellenabgleich: zuletzt 21.12. (27 unverändert, 0 Abweichungen, 8 nicht prüfbar). Nächster am Montag.
- Server: gesund. Tests: 39 bestanden.

## Verzeichnisse
- Offizielle MCP-Registry: eingetragen (0.2.0), am 23.12. geprüft.
- Glama: eingetragen, Note A, am 23.12. geprüft.
- awesome-remote-mcp-servers (punkpeye): eingetragen, am 23.12. geprüft.
- awesome-mcp-servers: offen. Pull Request 19292; die Liste enthält den Eintrag am 23.12. nicht.
- awesome-remote-mcp-servers (jaw9c): abgelehnt am 16.12. Nicht erneut einreichen.
- mcp.directory: am 23.11. eingereicht, am 21.12. nicht gefunden.
- mcpservers.org: am 25.11. eingereicht, Sichtbarkeit nicht prüfbar.
- PulseMCP: nicht prüfbar.
- Smithery: nicht eingetragen; am 21.12. nicht prüfbar.
- mcp.so: nicht möglich ohne Geld (39 $).

## Zuletzt erledigt
Lauf vom 23.12.2026:
- Server geprüft: Startseite, `/health`, `tools/list` (7 Werkzeuge), `katalog_status`, `pflichten`, `rechnung_vorpruefen` ohne Fehler.
- Klickzähler nachgeschärft: Headless-Browser senden beim direkten Aufruf ebenfalls „vom Menschen ausgelöst“. Gezählt wird jetzt nur, wenn der Klick zusätzlich von einer Seite von dutykit.dev kommt. Mit einem Browser geprüft, Test erweitert.
- Neuer Leitfaden: Widerrufsbutton nach § 356a BGB (seit 19.06.2026, Geltungsbeginn am Bundesgesetzblatt 2026 I Nr. 28 geprüft). Eingetragen in Blog, Startseite, Sitemap, `llms.txt`.
- Verlinkt vom Leitfaden zum Bestellbutton und vom meistgelesenen Leitfaden (30-Tage-Preis).
- Wettbewerb: `Ansvar-Systems/German-law-mcp` und `Ozycore/xrechnung-mcp` angesehen. Keine Änderung abgeleitet.
- Verzeichnisse geprüft, unverändert.

## Nicht geschafft
- Einreichung: keine. Stopp bis einschließlich 23.12. nach der Ablehnung bei jaw9c. Die kostenlosen Formulare sind ausgeschöpft.
- BMF-Regel zur E-Rechnung (Papier oder PDF für Umsätze vor 2027, wenn bis 30.06.2027 ausgestellt): nicht prüfbar. Die FAQ-Seite des BMF antwortete dreimal mit HTTP 503. Der Suchindex zeigt die Regel auf der BMF-Seite, den Wortlaut konnte der Agent nicht selbst abrufen. Katalog unverändert.

## Braucht Sie
- Weiterhin offen seit KW 50: Bitte die Absätze zur Zählung auf https://dutykit.dev/datenschutz.html lesen (Aufrufer unter „Freistufe“, Klickzähler).
