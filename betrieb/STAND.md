# DutyKit: Stand

Stand: 2027-01-02. Der Agent schreibt diese Seite bei jedem Lauf neu. Kurze Sätze, keine Erklärungen.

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
| Vorlagen bauen und prüfen lassen | Agent, Prüf-Agent | täglich |

## Läuft nicht allein
| Was | Warum |
|---|---|
| Bezahlung einschalten | wartet auf die Genehmigung in Luxemburg |
| Anmeldungen mit Code per Mail | Code geht an den Inhaber |
| Alles, was Geld kostet | nur der Inhaber |

## Zahlen
Abgerufen am 01.01.2027, 06:14 UTC.
- Zielzahl 1.000 Abrufe je Woche. Stand 26.12.–01.01.: 38 ohne Prüfsonden, davon katalog_status 14 und angebot 2 (können von Verzeichnissen kommen), übrige Werkzeuge 22.
- Je Werkzeug: katalog_status 14, rechnung_vorpruefen 7, ki_hinweis 4, pflichten 4, vat_pruefen 4, werbung_vorpruefen 3, angebot 2.
- Prüfsonden: 19.
- Unterschiedliche Aufrufer je Tag: 26.12.: 3, 27.12.: 2, 28.12.: 3, 29.12.: 4, 30.12.: 2, 31.12.: 2.
- Seitenaufrufe 26.12.–01.01.: 137. Startseite 38, Leitfaden Widerrufsbutton 29, Leitfaden 30-Tage-Preis 14, neuer Leitfaden Franchise Luxemburg 1.
- Klicks auf den nächsten Schritt: 30. Herkunft nach Domain: 0. Kopierknopf: 0.
- Katalog: 27 von 27 Einträgen belegt.
- Quellenabgleich: zuletzt 29.12. (26 unverändert, 1 Abweichung geklärt, 10 nicht prüfbar). Nächster am Montag.
- Server: gesund. Tests: 51 bestanden.

## Verzeichnisse
- Offizielle MCP-Registry: eingetragen (0.2.0), am 01.01. geprüft.
- Glama: eingetragen, Note A, am 01.01. geprüft.
- awesome-remote-mcp-servers (punkpeye): eingetragen, am 01.01. geprüft.
- mcpub.dev: eingetragen seit 25.12., am 30.12. geprüft.
- MCP Harbor: gelistet, automatisch aus der Registry, am 28.12. gefunden.
- awesome-mcp-servers: offen. Pull Request 19292; die Liste enthält den Eintrag am 01.01. nicht.
- awesome-remote-mcp-servers (jaw9c): abgelehnt am 16.12. Nicht erneut einreichen.
- mcp.directory: am 23.11. eingereicht, am 21.12. nicht gefunden.
- mcpservers.org: am 25.11. eingereicht, Sichtbarkeit nicht prüfbar.
- PulseMCP: nicht prüfbar.
- Smithery: nicht eingetragen; am 21.12. nicht prüfbar.
- mcp.so: nicht möglich ohne Geld (39 $).

## Zuletzt erledigt
Lauf vom 01.01.2027:
- Server geprüft: Startseite, `/health`, `tools/list` (7 Werkzeuge), `katalog_status`, `pflichten`, `rechnung_vorpruefen` ohne Fehler.
- Backlog: neuer Eintrag `lu-rechnung` (Pflichtangaben auf Rechnungen in Luxemburg, Art. 63 Abs. 8 und 10 Loi TVA), am koordinierten Text der Steuerverwaltung geprüft. Katalog jetzt 27 Einträge.
- Vorlagenbau (Branch `claude/dutykit-vorlagen`): neuer Entwurf `de-auskunft-dsgvo` (Auskunft nach Art. 15 DSGVO), Art. 12 und 15 im Wortlaut gelesen, `zu_pruefen`.
- Prüf-Agent (eigener Agent, frischer Kontext): 0 freigegeben, 0 abgelehnt, 3 nicht prüfbar (`de-widerruf-kauf`, `de-kuendigung-abo`, `de-kuendigung-mietwohnung`). Grund: BGB-Quellen bei gesetze-im-internet.de nicht abrufbar, das Bundesportal führt das BGB nicht. `de-auskunft-dsgvo` kam wegen der Obergrenze von 3 je Lauf nicht dran.
- Aus dem Prüflauf: `eu-dsgvo-information` um Vertreter, Weiterverarbeitung (Abs. 3) und Ausnahme (Abs. 4) ergänzt, am Wortlaut geprüft.
- Veröffentlichte Vorlagen: 0. Verbrauch: nicht messbar (Skill `explain-usage` nicht verfügbar).

Lauf vom 02.01.2027 (nur Vorlagen):
- Neuer Entwurf `de-loeschung-dsgvo` (Löschung nach Art. 17 DSGVO), Art. 12 und 17 im Wortlaut gelesen, `zu_pruefen`.
- Prüf-Agent: 0 freigegeben, 1 abgelehnt (`de-widerruf-kauf`: Erlöschen nach § 356 Abs. 4 BGB fehlte, Sonderregeln für Dienstleistungen und digitale Inhalte fehlten), 2 nicht prüfbar (BGB nicht abrufbar).
- `de-widerruf-kauf` nach der Ablehnung am Wortlaut von § 356 BGB nachgebessert, wieder `zu_pruefen`.
- Korrektur im Katalog: `eu-dsgvo-verzeichnis` nannte die Ausnahme für Betriebe unter 250 Beschäftigten falsch herum („nicht nur gelegentlich“). Richtig: nur bei gelegentlicher Verarbeitung. Am englischen und französischen Wortlaut bestätigt. Art. 10 ergänzt.
- Verbrauch: nicht messbar.

## Nicht geschafft
- Lauf vom 31.12.: Die tägliche Vorlagenaufgabe (Auftrag vom 30.12.) wurde nicht ausgeführt. Grund: Der Lauf las `AUFGABEN.md` aus dem lokalen Stand statt frisch von `origin/main` und hielt den Donnerstag für einen Tag ohne Aufgaben.
- Prüfsumme § 14 UStG neu setzen: weiter nicht möglich, gesetze-im-internet.de von hier nicht erreichbar.
- Einreichung: keine. Keinen weiteren kostenlosen Weg ohne fremdes Repository gefunden.
- Vorlagen: keine Freigabe möglich, solange gesetze-im-internet.de von hier nicht erreichbar ist. Drei der vier Entwürfe stützen sich auf das BGB.
- Frankreich und Belgien: nicht erneut geprüft.

## Braucht Sie
- Weiterhin offen seit KW 50: Bitte die Absätze zur Zählung auf https://dutykit.dev/datenschutz.html lesen (Aufrufer unter „Freistufe“, Klickzähler).
