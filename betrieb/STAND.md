# DutyKit: Stand

Stand: 2026-12-11. Der Agent schreibt diese Seite bei jedem Lauf neu. Kurze Sätze, keine Erklärungen.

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
Abgerufen am 11.12.2026.
- Aufrufe 05.–11.12.: 31 ohne Prüfsonden. Vorwoche (28.11.–04.12.): 22. Veränderung: +41 %.
- Je Werkzeug: katalog_status 16, angebot 3, ki_hinweis 3, vat_pruefen 3, werbung_vorpruefen 3, pflichten 2, rechnung_vorpruefen 1.
- Prüfsonden: 25 (Vorwoche 27).
- Unterschiedliche Aufrufer je Tag: noch keine Zahl. Die Zählung beginnt mit diesem Lauf.
- Seitenaufrufe der Website 05.–11.12.: 65 (Startseite 21, Leitfäden und Blog 34, Impressum und Datenschutz 10). Vorwoche: 41.
- Katalog: 26 von 26 Einträgen belegt.
- Quellenabgleich: zuletzt 07.12. (28 unverändert, 0 Abweichungen offen, 6 nicht prüfbar). Nächster am Montag.
- Server: gesund. Tests: 34 bestanden.

## Verzeichnisse
- Offizielle MCP-Registry: eingetragen (0.2.0).
- Glama: eingetragen, Note A.
- awesome-remote-mcp-servers (punkpeye): eingetragen, am 11.12. an der Liste geprüft.
- awesome-mcp-servers: offen. Ihre Antwort vom 09.12. steht im Pull Request 19292, der Betreuer hat noch nicht reagiert.
- awesome-remote-mcp-servers (jaw9c): offen. Ihr Pull Request 3792 vom 10.12. wartet auf den Betreuer.
- mcp.directory: am 23.11. eingereicht, noch nicht sichtbar.
- mcpservers.org: am 25.11. eingereicht, Sichtbarkeit nicht prüfbar.
- PulseMCP: nicht prüfbar (Seite sperrt automatische Abrufe).
- Smithery: nicht eingetragen.
- mcp.so: nicht möglich ohne Geld (39 $).

## Zuletzt erledigt
Lauf vom 11.12.2026:
- Auftrag vom 09.12., Punkt 1: Der Server zählt je Tag und Werkzeug, wie viele unterschiedliche Aufrufer es waren. `/health` zeigt die Zahl unter `aufrufer`. Auf der Platte steht nur die Zahl je Tag. Prüfsonden und der Prüfagent zählen nicht mit. Drei Tests.
- Die Datenschutzseite beschreibt die Zählung in einem neuen Absatz.
- Verzeichnisse geprüft. Der Eintrag bei awesome-remote-mcp-servers (punkpeye) ist bestätigt.
- Nachtrag zum 09.12.: Nach dem Merge lieferte eine von acht Gesundheitsprüfungen HTTP 502 (06:20 UTC), danach war der Server gesund. Vermutlich der Neustart beim Ausliefern; das Server-Log ist für den Agenten nicht einsehbar.

## Nicht geschafft
- Einreichung: keine. Formulare ausgeschöpft, Pull Requests in fremden Repositories kann der Agent nicht stellen.
- Erneut geprüft, weiter gesperrt: legifrance.gouv.fr (HTTP 403), ejustice.just.fgov.be (Bildabfrage).

## Braucht Sie
- Bitte den neuen Absatz zur Zählung der Aufrufer auf https://dutykit.dev/datenschutz.html lesen (unter „Freistufe“). Er ist mit diesem Lauf live.
