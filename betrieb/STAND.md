# DutyKit: Stand

Stand: 2026-12-25. Der Agent schreibt diese Seite bei jedem Lauf neu. Kurze Sätze, keine Erklärungen.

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
Abgerufen am 25.12.2026, 06:15 UTC.
- Aufrufe 19.–25.12.: 17 ohne Prüfsonden. Je Werkzeug: katalog_status 10, angebot 2, pflichten 1, ki_hinweis 1, vat_pruefen 1, rechnung_vorpruefen 1, werbung_vorpruefen 1.
- Prüfsonden: 26.
- Unterschiedliche Aufrufer je Tag: 22.12.: 1, 23.12.: 2, 24.12.: 3.
- Seitenaufrufe 19.–25.12.: 150. Je Tag: 22.12.: 20, 23.12.: 39, 24.12.: 33. Der neue Leitfaden zum Widerrufsbutton: 56 Aufrufe seit 23.12.
- Klicks auf den nächsten Schritt: 23.12.: 22 (vor dem neuen Filter), 24.12.: 0.
- Herkunft nach Domain: erste Meldung am 24.12. (aocr.org, 1). Kopierknopf: 0.
- Katalog: 26 von 26 Einträgen belegt.
- Quellenabgleich: zuletzt 21.12. (27 unverändert, 0 Abweichungen, 8 nicht prüfbar). Nächster am Montag.
- Server: gesund. Tests: 40 bestanden.

## Verzeichnisse
- Offizielle MCP-Registry: eingetragen (0.2.0), am 25.12. geprüft.
- Glama: eingetragen, Note A, am 25.12. geprüft.
- awesome-remote-mcp-servers (punkpeye): eingetragen, am 25.12. geprüft.
- awesome-mcp-servers: offen. Pull Request 19292; die Liste enthält den Eintrag am 25.12. nicht.
- awesome-remote-mcp-servers (jaw9c): abgelehnt am 16.12. Nicht erneut einreichen.
- mcp.directory: am 23.11. eingereicht, am 21.12. nicht gefunden.
- mcpservers.org: am 25.11. eingereicht, Sichtbarkeit nicht prüfbar.
- mcpub.dev: am 25.12., 06:32 UTC eingereicht und eingetragen. In der Suche des Verzeichnisses gefunden.
- PulseMCP: nicht prüfbar.
- Smithery: nicht eingetragen; am 21.12. nicht prüfbar.
- mcp.so: nicht möglich ohne Geld (39 $).

## Zuletzt erledigt
Lauf vom 25.12.2026:
- Server geprüft: Startseite, `/health`, `tools/list` (7 Werkzeuge), `katalog_status`, `pflichten`, `rechnung_vorpruefen` ohne Fehler.
- Auftrag vom 09.12., Punkt 4 begonnen: `quellen/quellen.json` führt den koordinierten Text der Loi TVA Luxemburg (Stand 01.01.2025) mit Quelle, Abrufdatum und Prüfsumme. Ein neuer Test prüft das Format.
- `lu-franchise-tva` am Gesetz im Journal officiel geprüft (Loi du 20 décembre 2024). Neu belegt: der Pflichtvermerk auf Rechnungen „TVA non applicable – Article 57bis de la loi modifiée du 12 février 1979“.
- `/.well-known/mcp.json` angelegt (Voraussetzung für die Einreichung bei mcpub.dev).
- Eingereicht bei mcpub.dev, eingetragen. Nach dem Merge 15 Minuten lang alle 8 Gesundheitsprüfungen gesund.

## Nicht geschafft
- Abzug als Datei: Die PDF der Loi TVA liegt nicht im Repo. Laut Deckblatt ist die Wiedergabe nur zu nicht kommerziellen Zwecken erlaubt. Eine Fassung zum 01.01.2026 war nicht abrufbar (HTTP 404).
- Frankreich und Belgien: legifrance.gouv.fr antwortete mit HTTP 403, ejustice.just.fgov.be mit „Request Rejected“.
- BMF-Regel zur E-Rechnung: weiter nicht prüfbar, die FAQ-Seite antwortete mit HTTP 503.

## Braucht Sie
- Neu: Darf der koordinierte Text der Loi TVA (PDF der Steuerverwaltung, Wiedergabe laut Deckblatt „à des fins exclusivement non commerciales“) ins öffentliche Repo? Ja heißt: Der Agent legt die Datei unter `quellen/` ab. Nein heißt: Es bleibt bei Adresse und Prüfsumme in `quellen/quellen.json`.
- Weiterhin offen seit KW 50: Bitte die Absätze zur Zählung auf https://dutykit.dev/datenschutz.html lesen (Aufrufer unter „Freistufe“, Klickzähler).
