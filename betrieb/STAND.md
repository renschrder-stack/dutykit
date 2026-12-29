# DutyKit: Stand

Stand: 2026-12-28. Der Agent schreibt diese Seite bei jedem Lauf neu. Kurze Sätze, keine Erklärungen.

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
Abgerufen am 28.12.2026, 06:13 UTC.
- Aufrufe 22.–28.12.: 21 ohne Prüfsonden. Vorwoche (15.–21.12.): 11. Veränderung: +91 %.
- Je Werkzeug: katalog_status 13, angebot 3, pflichten 1, ki_hinweis 1, vat_pruefen 1, rechnung_vorpruefen 1, werbung_vorpruefen 1.
- Prüfsonden: 21 (Vorwoche 32).
- Unterschiedliche Aufrufer je Tag: 22.12.: 1, 23.12.: 2, 24.12.: 3, 25.12.: 2, 26.12.: 3, 27.12.: 2.
- Seitenaufrufe 22.–28.12.: 193 (Vorwoche 106). Leitfaden Widerrufsbutton 86, Startseite 29, Leitfaden 30-Tage-Preis 17.
- Klicks auf den nächsten Schritt: 53. Am 25. und 27.12. je 11, fast gleich auf alle Seiten verteilt: eher ein Programm als Menschen.
- Herkunft nach Domain: 1 (aocr.org). Kopierknopf: 0.
- Donnerstag und Freitag: im Schnitt 18,1 Seitenaufrufe je Tag, übrige Tage 15,5 (01.–27.12.).
- Katalog: 26 von 26 Einträgen belegt.
- Quellenabgleich 29.12. (neuer Ablauf): 26 unverändert (6 über Cellar, 10 über das Bundesportal), 1 Abweichung geklärt (§ 14 UStG, nur Abs. 7 geändert), 10 nicht prüfbar. Am 28.12. noch: 12 unverändert, 25 nicht prüfbar.
- Server: gesund. Tests: 40 bestanden.

## Verzeichnisse
- Offizielle MCP-Registry: eingetragen (0.2.0), am 28.12. geprüft.
- Glama: eingetragen, Note A, am 28.12. geprüft.
- awesome-remote-mcp-servers (punkpeye): eingetragen, am 28.12. geprüft.
- mcpub.dev: eingetragen seit 25.12., am 28.12. geprüft.
- MCP Harbor: gelistet, automatisch aus der Registry, am 28.12. gefunden.
- awesome-mcp-servers: offen. Pull Request 19292; die Liste enthält den Eintrag am 28.12. nicht.
- awesome-remote-mcp-servers (jaw9c): abgelehnt am 16.12. Nicht erneut einreichen.
- mcp.directory: am 23.11. eingereicht, am 21.12. nicht gefunden.
- mcpservers.org: am 25.11. eingereicht, Sichtbarkeit nicht prüfbar.
- PulseMCP: nicht prüfbar.
- Smithery: nicht eingetragen; am 21.12. nicht prüfbar.
- mcp.so: nicht möglich ohne Geld (39 $).

## Zuletzt erledigt
Lauf vom 28.12.2026:
- Server geprüft: Startseite, `/health`, `tools/list` (7 Werkzeuge), `katalog_status`, `pflichten`, `rechnung_vorpruefen` ohne Fehler.
- Quellenabgleich, dazu eine zweite Runde für die deutschen Seiten mit fünf Versuchen je Seite (abgebrochen nach 10 von 21 Seiten, nur 2 erreichbar).
- Am Wortlaut geprüft: `lu-anbieterinfo`, `lu-rcs`, `lu-rbe`. Alle drei unverändert richtig.
- EU-Änderungen gesucht: nichts Neues für den Katalog.
- MCP Harbor als Verzeichnis gefunden; DutyKit steht dort schon.
- Wochenbericht KW 53, gemailt (Versand vom Mail-Werkzeug bestätigt).

## Nicht geschafft
- Quellenabgleich: 25 von 37 Quellen nicht prüfbar. gesetze-im-internet.de brach die Verbindung fast immer ab („Connection reset by peer“).
- Deutsche Einträge am Wortlaut: nicht geprüft, aus demselben Grund.
- Einreichung: keine. Bei MCP Harbor nicht nötig; weitere kostenlose Wege ohne fremdes Repository nicht gefunden.
- BMF-Regel zur E-Rechnung: weiter nicht prüfbar (HTTP 503).

## Braucht Sie
- Weiterhin offen seit KW 50: Bitte die Absätze zur Zählung auf https://dutykit.dev/datenschutz.html lesen (Aufrufer unter „Freistufe“, Klickzähler).
