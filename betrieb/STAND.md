# DutyKit: Stand

Stand: 2026-12-21. Der Agent schreibt diese Seite bei jedem Lauf neu. Kurze Sätze, keine Erklärungen.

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
Abgerufen am 21.12.2026, 06:27 UTC.
- Aufrufe 15.–21.12.: 9 ohne Prüfsonden. Vorwoche (08.–14.12.): 37. Veränderung: −76 %.
- Je Werkzeug: katalog_status 8, angebot 1.
- Prüfsonden: 29 (Vorwoche 27).
- Unterschiedliche Aufrufer je Tag: 15.12.: 1, 16.12.: 3, 17.12.: 2, 18.12.: 1, 19.12.: 1, 20.12.: 1.
- Seitenaufrufe der Website 15.–21.12.: 97 (Startseite 23, Leitfäden und Blog 62, Impressum und Datenschutz 12). Vorwoche: 95.
- Klicks auf den nächsten Schritt 18.–21.12.: 105. Mehr Klicks als Seitenaufrufe, fast gleich über alle Seiten verteilt: überwiegend automatische Abrufe. Ab heute zählen nur noch Klicks, die der Browser als vom Menschen ausgelöst meldet.
- Herkunft nach Domain: 0 Meldungen. Kopierknopf: 0 Klicks. Beides ist seit spätestens 21.12. live.
- Donnerstag und Freitag: im Schnitt 10,2 Seitenaufrufe je Tag, übrige Tage 9,3 (24.11.–20.12.). Kein deutlicher Unterschied.
- Katalog: 26 von 26 Einträgen belegt.
- Quellenabgleich 21.12.: 27 unverändert, 0 Abweichungen, 8 nicht prüfbar (6 EUR-Lex, 2 Verbindungsabbrüche).
- Server: gesund. Tests: 39 bestanden.

## Verzeichnisse
- Offizielle MCP-Registry: eingetragen (0.2.0).
- Glama: eingetragen, Note A.
- awesome-remote-mcp-servers (punkpeye): eingetragen, am 21.12. an der Liste geprüft.
- awesome-mcp-servers: offen. Pull Request 19292; die Liste enthält den Eintrag am 21.12. nicht.
- awesome-remote-mcp-servers (jaw9c): abgelehnt am 16.12. Nicht erneut einreichen.
- mcp.directory: am 23.11. eingereicht, am 21.12. nicht gefunden.
- mcpservers.org: am 25.11. eingereicht, Sichtbarkeit nicht prüfbar.
- PulseMCP: nicht prüfbar.
- Smithery: nicht eingetragen; am 21.12. nicht prüfbar (HTTP 404).
- mcp.so: nicht möglich ohne Geld (39 $).

## Zuletzt erledigt
Lauf vom 21.12.2026:
- Server geprüft: Startseite, `/health`, `tools/list` (7 Werkzeuge), `katalog_status`, `pflichten`, `rechnung_vorpruefen` ohne Fehler.
- Die Server-Regel `script-src 'self'` ist live. `/dk.js` lädt.
- Klickzähler repariert: Crawler zählen nicht mehr mit. Ein neuer Prüfschritt im Test.
- Quellenabgleich in zwei Durchläufen.
- Sechs Einträge am Wortlaut geprüft. `lu-niederlassung` nennt jetzt auch die Industrie (Art. 1) und hat eine Prüfsumme.
- EU-Änderungen gesucht: Digital Omnibus weiter nur Verhandlungsmandat des Rates.
- Wochenbericht KW 52, gemailt (Versand vom Mail-Werkzeug bestätigt).

## Nicht geschafft
- Einreichung: keine. Stopp bis 23.12. nach der Ablehnung bei jaw9c.
- `de-e-rechnung`: Meldung über eine BMF-Nichtbeanstandung bis 30.06.2027 nicht an der Quelle geprüft. Die BMF-Seite antwortete mit HTTP 503.
- Prüfsummen von § 14 GewO und § 4 PAngV: in beiden Durchläufen Verbindungsabbruch.

## Braucht Sie
- Weiterhin offen seit KW 50: Bitte die Absätze zur Zählung auf https://dutykit.dev/datenschutz.html lesen (Aufrufer unter „Freistufe“, Klickzähler).
