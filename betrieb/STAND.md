# DutyKit: Stand

Stand: 2026-12-18. Der Agent schreibt diese Seite bei jedem Lauf neu. Kurze Sätze, keine Erklärungen.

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
Abgerufen am 18.12.2026, 06:14 UTC.
- Aufrufe 12.–18.12.: 30 ohne Prüfsonden. Vorwoche (05.–11.12.): 32. Veränderung: −6 %.
- Je Werkzeug: katalog_status 14, ki_hinweis 3, pflichten 3, vat_pruefen 3, werbung_vorpruefen 3, angebot 2, rechnung_vorpruefen 2.
- Prüfsonden: 25 (Vorwoche 28).
- Unterschiedliche Aufrufer je Tag: 12.12.: 2, 13.12.: 2, 14.12.: 4, 15.12.: 1, 16.12.: 3, 17.12.: 2. Für den 18.12. noch kein Wert.
- Seitenaufrufe der Website 12.–18.12.: 103 (Startseite 27, Leitfäden und Blog 63, Impressum und Datenschutz 13). Vorwoche: 70.
- Klicks auf den nächsten Schritt: noch keine Zahl. Die Zählung beginnt mit diesem Lauf.
- Katalog: 26 von 26 Einträgen belegt.
- Quellenabgleich: zuletzt 14.12. (28 unverändert, 0 Abweichungen, 6 nicht prüfbar). Nächster am Montag.
- Server: gesund. Tests: 37 bestanden.

## Verzeichnisse
- Offizielle MCP-Registry: eingetragen (0.2.0).
- Glama: eingetragen, Note A.
- awesome-remote-mcp-servers (punkpeye): eingetragen, am 18.12. an der Liste geprüft.
- awesome-mcp-servers: offen. Pull Request 19292; die Liste enthält den Eintrag am 18.12. nicht.
- awesome-remote-mcp-servers (jaw9c): abgelehnt am 16.12., ohne Kommentar. Nicht erneut einreichen.
- mcp.directory: am 23.11. eingereicht, noch nicht sichtbar.
- mcpservers.org: am 25.11. eingereicht, Sichtbarkeit nicht prüfbar.
- PulseMCP: nicht prüfbar (Seite sperrt automatische Abrufe).
- Smithery: nicht eingetragen.
- mcp.so: nicht möglich ohne Geld (39 $).

## Zuletzt erledigt
Lauf vom 18.12.2026:
- Auftrag vom 09.12., Punkt 2 (b): `/health` zeigt unter `seiten.je_tag` die Seitenaufrufe je Tag der letzten 28 Tage.
- Auftrag vom 09.12., Punkt 3: Startseite und alle sieben Leitfäden haben einen Kasten „Next step“ mit dem Verbindungsbefehl, einem gezählten Link und Kontakt per Mail. `/health` zeigt die Klicks unter `klicks`. Gespeichert wird nur eine Zahl je Tag und Seite.
- Die Datenschutzseite beschreibt den Klickzähler in einem neuen Absatz.
- Drei neue Tests.
- Verzeichnisse geprüft, unverändert.

## Nicht geschafft
- Auftrag vom 09.12., Punkt 2 (a), Herkunft nach Domain: blockiert. Die Server-Einstellung in `deploy/Caddyfile` verbietet Skripte und sendet keine Herkunft mit. Der Pfad ist geschützt. Deshalb heute zusätzlich Punkt 3 umgesetzt.
- Kopierknopf aus Punkt 3: nicht gebaut, braucht dasselbe Skript.
- Einreichung: keine. Stopp bis 23.12. nach der Ablehnung bei jaw9c.
- Erneut geprüft: legifrance.gouv.fr weiter gesperrt (HTTP 403). ejustice.just.fgov.be antwortete heute mit HTTP 200 ohne Bildabfrage; der Inhalt ist noch nicht geprüft.

## Braucht Sie
- Neu: Für die Herkunft der Besucher und einen Kopierknopf braucht die Website ein eigenes kleines Skript. Dafür in `deploy/Caddyfile`, Zeile 21, `script-src 'none'` durch `script-src 'self'` ersetzen (erlaubt nur Skripte von dutykit.dev). Ohne diese Änderung bleibt Punkt 2 (a) offen.
- Neu: Pull Request https://github.com/renschrder-stack/dutykit/pull/39 (Auftrag „MCP Server Card“) liegt seit 14.12. offen. Der Agent mergt fremde Pull Requests nicht; bitte mergen oder schließen.
- Weiterhin offen seit 11.12.: Bitte die Absätze zur Zählung auf https://dutykit.dev/datenschutz.html lesen (Aufrufer unter „Freistufe“, neu: Klickzähler).
