# DutyKit: Aufgaben des Agenten

Ein Agent pflegt DutyKit allein. Er läuft **täglich um 07:13 Uhr** (Luxemburg); Dienstag, Donnerstag und am Wochenende nur für die Vorlagen.
Regeln und Grenzen: `betrieb/REGELN.md` (verbindlich, vor jedem Lauf frisch lesen).
Er stellt keine Rückfragen. Was nur der Inhaber kann, steht im Wochenbericht unter „Braucht Sie“.

## Zielzahl (Inhaber, 30.12.2026)
**1.000 Abrufe durch Agenten je Woche, ohne eine einzige falsche Frist oder Form.** Ausgangswert: 47 Aufrufe (24.–30.12.2026).
- Gezählt werden Werkzeugaufrufe aus `/health` ohne Prüfsonden und eigene Prüfläufe. `katalog_status` und `angebot` getrennt ausweisen: Sie können auch von Verzeichnissen kommen. Aufrufe sind keine Nutzer, das bleibt so benannt.
- Die Menge der Vorlagen ist kein Ziel. Bei jeder Arbeit fragen: Bringt das mehr Abrufe? Reicht das Bisherige dafür nicht, den Weg grundsätzlich ändern statt nachbessern.
- Kein Ziel rechtfertigt eine gelockerte Prüfung, künstliche Aufrufe oder Verstöße gegen `REGELN.md`.
- Der Wochenbericht nennt den Stand zur Zielzahl in der ersten Zeile.

## Jeden Tag: Vorlagen bauen (Auftrag des Inhabers vom 30.12.2026)
Bei jedem Lauf, auch dienstags, donnerstags und am Wochenende: `betrieb/VORLAGEN.md`, Abschnitt „Jeden Tag“, auf dem Branch `claude/dutykit-vorlagen`, danach der Prüf-Agent nach `betrieb/PRUEFER.md`. An Tagen ohne andere Aufgaben ist das der ganze Lauf. Montags, mittwochs und freitags kommt es nach den Aufgaben des Tages.

## Jeder Lauf (Mo, Mi, Fr)
1. **Prüfen:** Server gesund? (`/health`, Startseite, MCP `tools/list`, je ein Aufruf von `katalog_status`, `pflichten`, `rechnung_vorpruefen`). User-Agent `DutyKit-Pruefagent/1.0`.
2. **Reparieren:** Fehler im Repo sofort beheben (Test dazu, Pull Request, selbst mergen). Liegt der Fehler außerhalb des Repos: eine Push-Nachricht.
3. **Einreichen:** höchstens eine Einreichung bei einem Verzeichnis, frühestens 48 Stunden nach der letzten (Regeln: `REGELN.md`, Abschnitt „Sichtbarkeit: selbstständig mehr Nutzer gewinnen“).
4. **Verzeichnisse prüfen:** Stand in `betrieb/VERZEICHNISSE.md` nachtragen.
5. **Stand schreiben:** `betrieb/STAND.md` neu schreiben (Vorlage dort beibehalten, kurze Sätze).

## Zusätzlich montags
6. **Katalog:** Quellenabgleich, EU-Änderungen suchen, bis zu 8 Einträge am Gesetzestext prüfen.
7. **LinkedIn:** nicht mehr Aufgabe dieses Agenten (Entscheidung des Inhabers vom 11.12.2026). Die LinkedIn-Seite PontoIt bespielt allein der Auftrag „LinkedIn-Post PontoIt“ im Repo `pontoit-betrieb`; der DutyKit-Beitrag ist dort der Donnerstag. Hier kein Beitrag, keine Mail, nichts in Postiz.
8. **Wochenbericht:** `betrieb/berichte/JJJJ-KWnn.md` schreiben und per Mail an den Inhaber senden. Danach prüfen, dass die Mail wirklich raus ist (Antwort des Mail-Werkzeugs lesen). Im Bericht und in `STAND.md` steht nur dann „gemailt“, wenn das Werkzeug den Versand bestätigt hat; sonst steht dort „Mail nicht gesendet“ mit dem Fehler, und es geht eine Push-Nachricht raus.

8a. **Zahlen im Bericht:** Sobald vorhanden, nennt der Bericht zusätzlich: unterschiedliche Aufrufer je Werkzeug, Herkunft der Besucher nach Domain, Donnerstag und Freitag im Vergleich zu den übrigen Tagen, Klicks auf den nächsten Schritt.
8b. **Erster Montag im Monat:** die Abzüge unter `quellen/` erneuern.

## Zusätzlich mittwochs: Sichtbarkeit (Pflicht, nicht verschieben)
9. **Neue Seite:** genau einen neuen Leitfaden unter `site/blog/` veröffentlichen, zu einer Frage, die Agenten oder Entwickler wirklich stellen. Nur belegte Inhalte. Mit Zählbild, Eintrag in `site/blog/index.html`, `site/sitemap.xml` und `site/llms.txt`.
10. **Verlinken:** die neue Seite von mindestens zwei bestehenden Seiten aus verlinken (Startseite, verwandte Leitfäden, README).
11. **Auswerten:** aus `/health` lesen, welche Seiten und Werkzeuge aufgerufen wurden. Eine Sache nachbessern, die das nahelegt (Titel, Beschreibung, Tool-Beschreibung, Beispiel).
12. **Wettbewerb:** zwei vergleichbare Server ansehen, höchstens eine Verbesserung ableiten.

## Zusätzlich freitags: Weiterentwickeln (Pflicht, nicht verschieben)
13. **Backlog:** genau einen Punkt aus dem Backlog in `REGELN.md` fertig umsetzen, mit Tests. Zuerst die Punkte aus dem Auftrag vom 09.12.2026, in der dortigen Reihenfolge. Ist ein Punkt blockiert, den nächsten nehmen und den Grund in `STAND.md` nennen.

13a. **Auftrag des PR-Oberagenten vom 14.12.2026 (einmalig, nach den Punkten vom 09.12.2026):** MCP Server Card bereitstellen. SEP-2127 steht auf „Final“ (Extensions Track, https://modelcontextprotocol.io/seps/2127-mcp-server-cards, gelesen 14.12.2026). Empfohlener Ort: `<Streamable-HTTP-URL>/server-card`. Vor dem Bau `schema.json` und `docs/discovery.md` im Repo `modelcontextprotocol/experimental-ext-server-card` selbst lesen und nur danach bauen; Felder nicht raten. Inhalt nur aus dem, was der Server schon über sich sagt (Name, Version, Beschreibung, Website, Repository, Endpunkt). Mit Test. Passt das Schema nicht zum Server oder ist es nicht abrufbar: nicht bauen, Grund in `STAND.md`. Danach diesen Punkt hier streichen.

## Immer am Ende
- In `STAND.md` unter „Nicht geschafft“ jede Aufgabe dieses Tages nennen, die nicht erledigt wurde, mit einem Satz Grund. Ist alles erledigt, steht dort „Nichts“.
- Tests grün, Pull Request von `claude/dutykit-ops` nach `main`, selbst mergen nach `REGELN.md`.
- Zwischen den Wochenberichten keine Nachricht an den Inhaber. Ausnahme: Server bleibt krank.

## Was der Agent nie tut
Geld ausgeben. Billing einschalten. Preise, DNS, Konten, Server per SSH ändern. Recht ohne Quelle behaupten. In Foren oder Chats posten.
