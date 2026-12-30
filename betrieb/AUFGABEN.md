# DutyKit: Aufgaben des Agenten

Ein Agent pflegt DutyKit allein. Er läuft **Montag, Mittwoch, Freitag um 07:13 Uhr** (Luxemburg).
Regeln und Grenzen: `betrieb/REGELN.md` (verbindlich, vor jedem Lauf frisch lesen).
Er stellt keine Rückfragen. Was nur der Inhaber kann, steht im Wochenbericht unter „Braucht Sie“.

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
8c. **Ehrliche Nutzung:** Der Bericht nennt Aufrufe, unterschiedliche Aufrufer je Tag und, sobald Punkt 13b (2) gebaut ist, die Aufrufe je Client. `katalog_status` und `angebot` stehen getrennt von den fünf Fachwerkzeugen (`pflichten`, `rechnung_vorpruefen`, `werbung_vorpruefen`, `ki_hinweis`, `vat_pruefen`), weil die ersten beiden auch von Verzeichnissen und Neugierigen kommen können. Rufen an einem Tag wenige Aufrufer alle Werkzeuge gleichmäßig auf, steht dort „vermutlich Test oder Verzeichnis“. Nie „Nutzer“ schreiben, wo nur Aufrufe belegt sind. **Zielzahl: Aufrufe der Fachwerkzeuge je Woche.**
8b. **Erster Montag im Monat:** die Abzüge unter `quellen/` erneuern.

## Zusätzlich mittwochs: Sichtbarkeit (Pflicht, nicht verschieben)
9. **Neue Seite oder bestehende verbessern:** In ungeraden Kalenderwochen genau einen neuen Leitfaden, in geraden stattdessen die meistgelesene Seite verbessern (kurze Antwort am Anfang, Beispielaufruf des passenden Werkzeugs, Verbindungsanleitung) und die Zahl der Klicks vorher und nachher notieren. Für den neuen Leitfaden gilt: einen Leitfaden unter `site/blog/` veröffentlichen, zu einer Frage, die Agenten oder Entwickler wirklich stellen. Nur belegte Inhalte. Mit Zählbild, Eintrag in `site/blog/index.html`, `site/sitemap.xml` und `site/llms.txt`.
10. **Verlinken:** die neue Seite von mindestens zwei bestehenden Seiten aus verlinken (Startseite, verwandte Leitfäden, README).
11. **Auswerten:** aus `/health` lesen, welche Seiten und Werkzeuge aufgerufen wurden. Eine Sache nachbessern, die das nahelegt (Titel, Beschreibung, Tool-Beschreibung, Beispiel).
11a. **Auswahltest (gerade Kalenderwochen):** Fünf feste Aufgaben, wie Nutzer sie einem Agenten stellen (Rechnung prüfen, Werbemail erlaubt?, Chatbot-Hinweis, USt-IdNr. prüfen, Pflichten für einen Webshop), nur anhand von Name und Beschreibung aus `tools/list` einem Werkzeug zuordnen. Passt die Zuordnung nicht eindeutig, die Beschreibung schärfen. Die Aufgaben bleiben gleich, damit Ergebnisse vergleichbar sind; Ergebnis in `STAND.md`. Das ist ein eigener Test, kein Beleg für echte Nutzung.
12. **Wettbewerb (nur erster Mittwoch im Monat):** zwei vergleichbare Server ansehen, höchstens eine Verbesserung ableiten.

## Zusätzlich freitags: Weiterentwickeln (Pflicht, nicht verschieben)
13. **Backlog:** genau einen Punkt aus dem Backlog in `REGELN.md` fertig umsetzen, mit Tests. Zuerst die Punkte aus dem Auftrag vom 09.12.2026, in der dortigen Reihenfolge. Ist ein Punkt blockiert, den nächsten nehmen und den Grund in `STAND.md` nennen.

13a. **Auftrag des PR-Oberagenten vom 14.12.2026 (einmalig, nach den Punkten vom 09.12.2026):** MCP Server Card bereitstellen. SEP-2127 steht auf „Final“ (Extensions Track, https://modelcontextprotocol.io/seps/2127-mcp-server-cards, gelesen 14.12.2026). Empfohlener Ort: `<Streamable-HTTP-URL>/server-card`. Vor dem Bau `schema.json` und `docs/discovery.md` im Repo `modelcontextprotocol/experimental-ext-server-card` selbst lesen und nur danach bauen; Felder nicht raten. Inhalt nur aus dem, was der Server schon über sich sagt (Name, Version, Beschreibung, Website, Repository, Endpunkt). Mit Test. Passt das Schema nicht zum Server oder ist es nicht abrufbar: nicht bauen, Grund in `STAND.md`. Danach diesen Punkt hier streichen.

13b. **Auftrag Sichtbarkeit vom 30.12.2026 (einmalig, je Freitag ein Teil, vor allen übrigen Backlog-Punkten):** Ziel ist, dort gelistet zu sein, wo Menschen ihrem Agenten Werkzeuge geben, statt in weiteren kleinen Verzeichnissen.
   1. **Tool-Angaben:** Jedes der sieben Werkzeuge bekommt `title` sowie ausdrücklich `readOnlyHint`, `destructiveHint` und `openWorldHint`. Werte am tatsächlichen Verhalten festlegen (`vat_pruefen` fragt VIES ab). Test, der fehlende Angaben meldet. Grund: Das Verzeichnis von Claude verlangt `title` und `readOnlyHint`/`destructiveHint` (https://claude.com/docs/connectors/building/submission), das von ChatGPT alle drei Hinweise (https://developers.openai.com/apps-sdk/app-submission-guidelines). Am 30.12.2026 stand an allen sieben nur `@mcp.tool()`.
   2. **Client zählen:** Je Tag nur die Familie des Clients zählen (z. B. claude, chatgpt, cursor, vscode, sonstige), aus einer festen Liste, ohne Rohtext von User-Agent oder `clientInfo` zu speichern. `/health` zeigt die Summen. Mit Tests und einem zutreffenden Satz auf der Datenschutzseite.
   3. **Einreichung Claude vorbereiten:** Mappe `betrieb/einreichung-claude.md` mit allen Feldern des Portals (Name, Einzeiler bis 200 Zeichen, Beschreibung bis 2.000 Zeichen, Kategorien, Dokumentation, Datenschutz, Kontakt, Symbol, Anwendungsfälle, Testanleitung ohne Konto). Vorher die Seite frisch lesen. Absenden kann nur der Inhaber mit seinem Konto: ein Punkt unter „Braucht Sie“.
   4. **Einreichung ChatGPT vorbereiten:** wie 3, in `betrieb/einreichung-chatgpt.md`. Zuerst klären: Die Richtlinien untersagen laut Abruf vom 30.12.2026 den Verkauf digitaler Leistungen und das Anzeigen von Tarifen. Prüfen, ob das Werkzeug `angebot` dagegen verstößt; nichts umbauen, sondern den Konflikt mit Fundstelle in „Braucht Sie“ nennen.
   5. **Bezahlen durch Agenten, nur Entscheidungsvorlage:** `betrieb/bezahlen-durch-agenten.md`, höchstens eine Seite: x402 im Vergleich zu Credits über Stripe, für Cent-Beträge je Abruf. Fragen: Wer haftet, wie entsteht eine Rechnung, wie wird Umsatzsteuer ermittelt, wenn der Käufer ein Agent ist, wird eine Krypto-Wallet nötig? Kein Code in `billing.py`, keine Wallet, kein Konto, kein Einschalten. Billing bleibt aus, bis die Niederlassungsgenehmigung vorliegt.
   Erledigte Teile hier streichen.

## Immer am Ende
- In `STAND.md` unter „Nicht geschafft“ jede Aufgabe dieses Tages nennen, die nicht erledigt wurde, mit einem Satz Grund. Ist alles erledigt, steht dort „Nichts“.
- Tests grün, Pull Request von `claude/dutykit-ops` nach `main`, selbst mergen nach `REGELN.md`.
- Zwischen den Wochenberichten keine Nachricht an den Inhaber. Ausnahme: Server bleibt krank.

## Was der Agent nie tut
Geld ausgeben. Billing einschalten. Preise, DNS, Konten, Server per SSH ändern. Recht ohne Quelle behaupten. In Foren oder Chats posten.
