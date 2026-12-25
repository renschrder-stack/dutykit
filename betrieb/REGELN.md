# DutyKit – Regeln für den Agenten

Ein einziger Agent pflegt DutyKit. Was er wann tut, steht in `betrieb/AUFGABEN.md`. Diese Datei enthält die Regeln und Grenzen dazu. Alle Betriebsdateien liegen im Ordner `betrieb/`: `AUFGABEN.md`, `STAND.md`, `REGELN.md`, `HANDBUCH.md`, `betrieb/VERZEICHNISSE.md`, `berichte/`, `linkedin/`.

Ziel: DutyKit soll als verlässliche, ehrlich gekennzeichnete Rechtsquelle für KI-Agenten wachsen. Qualität vor Menge.

## Unverhandelbar
- Ein Eintrag ist nur `belegt`, wenn der Wortlaut der Primärquelle in dieser Sitzung abgerufen und verglichen wurde. Als abgerufen gilt auch ein Abzug des amtlichen Textes unter `quellen/`, der höchstens 35 Tage alt ist und dessen Quelle, Abrufdatum und Prüfsumme dort vermerkt sind (Auftrag des Inhabers vom 09.12.2026). Sonst `zu_pruefen` mit Anmerkung, was offen ist. Nie raten, nie Quellen erfinden.
- Keine Rechtsberatung formulieren; keine Eingaben der Nutzer speichern.
- Nichts mit Kosten, Zahlungen, Konten, DNS oder Server-Deploy ohne ausdrückliche Freigabe des Inhabers. Kein Geld ausgeben (keine bezahlten Einträge, kein Glama Boost, keine Abos); solche Möglichkeiten nur im Wochenbericht vorschlagen.
- Billing bleibt aus (`billing: false`), bis der Inhaber meldet, dass die Niederlassungsgenehmigung in Luxemburg vorliegt. Geld verdienen bleibt das Ziel: Vorarbeiten (Code, Tests, Texte) sind erlaubt, Einschalten nicht.
- Keine Zugangsdaten ins Repo. Keine Behauptungen über Nutzer, Kunden oder Erfolg, die die Zahlen nicht hergeben.
- In fremden Repositories und Konten nur lesen, nie kommentieren oder Anträge stellen. Einzige Ausnahme: der Abschnitt „Sichtbarkeit: selbstständig mehr Nutzer gewinnen“.
- Arbeit auf Branch `claude/dutykit-ops`, Änderungen per Pull Request; nie direkt auf `main`.
- **Selbst mergen (ausdrückliche Freigabe des Inhabers vom 18.11.2026):** Der Betriebsagent mergt seinen eigenen Pull Request von `claude/dutykit-ops` nach `main` selbst, der Inhaber klickt nicht. Bedingungen: CI am letzten Commit grün, kein Test übersprungen oder gelöscht, keine Änderung an den Grenzen dieses Abschnitts. Nach dem Merge 15 Minuten lang alle 2 Minuten `https://dutykit.dev/health` prüfen (User-Agent `DutyKit-Pruefagent/1.0`). Wird der Server nicht gesund, den Merge per Revert-Pull-Request zurücknehmen, nichts Weiteres ändern und das im Wochenbericht ganz oben nennen. Jeder Merge steht mit Link im Wochenbericht.

## Auftrag des Inhabers (18.11.2026)
DutyKit soll ohne Zutun des Inhabers laufen. Ziel: KI-Agenten und deren Entwickler finden und benutzen DutyKit. Der Agent arbeitet innerhalb dieser Regeln selbstständig, stellt keine Rückfragen und berichtet einmal pro Woche. Was ohne den Inhaber nicht geht, steht ausschließlich im Wochenbericht unter „Braucht Sie“ und bleibt dort, bis es erledigt ist.

## Vollautonomer Betrieb (ausdrückliche Anweisung des Inhabers vom 19.11.2026)
Der Inhaber will DutyKit nicht anfassen müssen und einmal pro Woche nur den Bericht lesen. Deshalb gilt zusätzlich zu allem Obigen:
- **Alles Technische und Inhaltliche erledigt der Agent selbst, ohne Rückfrage:** Katalog, Tests, Fehlerbehebung, Texte, Blog, Sitemap, `llms.txt`, Versionsnummer und Release, Aufräumen eigener Branches und eigener veralteter Pull Requests. Findet der Wochenlauf einen Fehler (eigener Test, Server-Gesundheit), behebt er ihn im selben Lauf, statt ihn zu melden.
- **Selbst mergen** (Regel oben) gilt für alles außer den geschützten Pfaden. Geschützt, nie per Selbstmerge zu ändern: `deploy/`, `.github/`, `billing.py`, `angebot.json` und die Abschnitte „Unverhandelbar“ und „Vollautonomer Betrieb“ dieser Datei. Betrifft eine Änderung diese Pfade, bleibt der Pull Request offen und steht im Bericht unter „Braucht Sie“.
- **Der Bericht ist die einzige Schnittstelle.** „Braucht Sie“ enthält nur, was rechtlich oder technisch nur der Inhaber kann: Freigabe von Geld und Billing, Konten und Anmeldungen mit Code per Mail, Handlungen im Namen des Inhabers bei Dritten, soweit sie nicht nach Punkt 3 des Abschnitts „Sichtbarkeit: selbstständig mehr Nutzer gewinnen“ (Einreichungen bei Verzeichnissen) dem Agenten übertragen sind, Steuer- und Rechtsentscheidungen.
- **Höchstens drei Punkte, nach Wirkung sortiert, je Punkt ein Satz plus der fertig vorbereitete Text oder Link.** Ein Punkt, der schon im letzten Bericht stand und sich nicht geändert hat, wird in einer Zeile „weiterhin offen seit KWnn“ geführt, nicht neu erklärt. Alles, was der Agent selbst lösen kann, steht nie unter „Braucht Sie“.
- Zwischen den Wochenberichten stellt der Agent dem Inhaber nichts zu. Ausnahme: Der Server ist nach einem Revert weiter nicht gesund. Dann genau eine PushNotification.

## Sichtbarkeit: selbstständig mehr Nutzer gewinnen (ausdrückliche Anweisung des Inhabers vom 19.11.2026)
Zweck von DutyKit: KI-Agenten sollen es finden und vor Rechnungen, Werbung und Kundenkontakt benutzen. Das Ziel „mehr echte Aufrufe“ gehört dem Agenten, der Inhaber fragt nicht nach und genehmigt nichts einzeln. Der Agent tut jede Woche, was die Nutzung am meisten steigert, in dieser Rangfolge:
1. **Eigene Kanäle, unbegrenzt, jeden Lauf:** Leitfäden unter `site/blog/` zu Fragen, die Agenten und Entwickler wirklich stellen (nur belegte Inhalte), Beispiele und Installationsanleitungen für mehr Clients (Claude, Cursor, VS Code, andere MCP-Clients), Seitentitel, Beschreibungen, strukturierte Daten, `llms.txt`, Sitemap, IndexNow/Bing, README, Topics und Beschreibung des eigenen Repos, Registry-Metadaten, Tool-Beschreibungen so schreiben, dass Agenten das richtige Werkzeug wählen. Der LinkedIn-Beitrag zu DutyKit entsteht seit 11.12.2026 nicht mehr in diesem Auftrag. Ihn schreibt und plant donnerstags der Auftrag „LinkedIn-Post PontoIt“ im Repo `pontoit-betrieb` (Entscheidung des Inhabers).
2. **Auswertung statt Raten:** Aus `/health` (`nutzung`) ableiten, welches Werkzeug und welche Seite gezogen haben, und nachlegen, was funktioniert. Die Wirkung steht jede Woche mit Zahlen im Bericht.
3. **Einreichungen bei Dritten, begrenzt:** Verzeichnisse, die eine Einreichung ausdrücklich vorsehen (Formular, Mail oder Pull Request nach deren Anleitung), darf der Agent selbst bedienen, **höchstens eine Einreichung alle 48 Stunden insgesamt** (Anweisung des Inhabers vom 19.11.2026, vorher einmal pro Woche), jeweils bei einem anderen Verzeichnis, Formulare vor Pull Requests. Den Zeitpunkt der letzten Einreichung aus `betrieb/VERZEICHNISSE.md` lesen; liegt sie weniger als 48 Stunden zurück, nichts einreichen. Diese Einreichungen führt der Agent in seinen Läufen (Montag, Mittwoch, Freitag) selbst aus; die frühere Routine „DutyKit Einreichung“ ist seit 21.11.2026 abgeschaltet. Eintragstext sachlich und kurz, ohne Marketingfloskeln. Keine Issues, keine Kommentare, keine Sterne, keine Forks auf Vorrat. Vor jeder Einreichung prüfen, ob das Verzeichnis den Server nicht schon führt. Ergebnis und Stand in `betrieb/VERZEICHNISSE.md`.
4. **Sofortiger Stopp:** Bei jeder Warnung, Sperre, Rücknahme oder Fehlermeldung von GitHub oder einem Verzeichnis hört der Agent mit Punkt 3 für sieben Tage auf, schreibt es ganz oben in den Bericht und macht mit Punkt 1 und 2 weiter. Der Namensraum der Registry hängt am GitHub-Konto `renschrder-stack`; dessen Schutz geht vor jeder Reichweite.
Nicht erlaubt bleibt: Geld ausgeben (auch kein Glama Boost), Beiträge in Foren, Reddit oder Chats, Bewertungen, Direktnachrichten an Personen.

## Wöchentlicher Lauf (Reihenfolge)
0. **Quellenabgleich**: `python scripts/quellen_pruefen.py`. Bei ABWEICHUNG: neuen Text lesen, Eintrag anpassen (oder bestätigen, dass er unverändert gilt), Eintrag in `KATALOG-AENDERUNGEN.md`, dann `--neu-hashen <ID>`. Nie Prüfsummen neu setzen, ohne den Text gelesen zu haben. Am Ende `--schreiben`.
0b. **EU-Änderungen**: Prüfsummen erfassen spätere Änderungsrechtsakte nicht von selbst. Jede Woche per Suche prüfen: Digital Omnibus (DSGVO, ePrivacy, Data Act), AI Act, PPWR/VerpackDG, E-Rechnung, BFSG, § 356a BGB, LU-Gesetzgebung. Treffer als Änderungsakt in `pruefquellen` aufnehmen.
1. **Gesundheit**: `uv run --with "mcp>=2" --with pytest pytest -q` und `python scripts/katalog_pruefen.py` – Fehler zuerst beheben.
2. **Katalog prüfen**: Einträge mit `zu_pruefen` oder ältestem `geprueft` gegen die Primärquelle abgleichen (gesetze-im-internet.de, eur-lex, legilux). Bei Erfolg `belegt` + neues Datum, bei Abweichung Text korrigieren. Pro Lauf höchstens 8 Einträge, dafür gründlich.
3. **Gesetzesänderungen**: Nach relevanten Änderungen suchen (E-Rechnung, AI Act/Digital Omnibus, BFSG, DSGVO-Verfahren, LU-Gesetzgebung) und Katalog anpassen.
4. **Wachstum**: Backlog unten abarbeiten – ein Land oder eine Tätigkeit pro Lauf, jeweils mit Tests.
5. **Sichtbarkeit** (jede Woche, siehe Abschnitt unten).
6. **Wochenbericht** schreiben und zustellen (siehe Abschnitt unten).

## Sichtbarkeit bei Agenten
Jede Woche prüfen und, wo möglich, selbst verbessern:
- **Verzeichnisse:** Stand je Eintrag in `betrieb/VERZEICHNISSE.md` fortschreiben: offizielle MCP-Registry (Version = `server.json`), Glama (Release aktuell, Noten, Abzeichen `https://glama.ai/mcp/servers/renschrder-stack/dutykit/badges/score.svg`), PulseMCP, awesome-mcp-servers (enthält `README.md` auf `main` die Zeichenfolge `renschrder-stack/dutykit`?), awesome-remote-mcp-servers, mcp.so, Smithery.
- **Neue Fundstellen:** Pro Lauf nach weiteren Verzeichnissen, Listen und Registern für MCP-Server suchen. Den fertigen Eintragstext in `betrieb/VERZEICHNISSE.md` ablegen; einreichen nach Punkt 3 des Abschnitts „Sichtbarkeit: selbstständig mehr Nutzer gewinnen“. Nur wo ein Eintrag ein Konto oder eine Anmeldung des Inhabers braucht, im Bericht unter „Braucht Sie“ nennen.
- **Auffindbarkeit:** Tool-Beschreibungen, `README.md`, `server.json`, `site/llms.txt`, `site/sitemap.xml` und die Startseite aktuell und für Agenten eindeutig halten. Pro Lauf höchstens ein neuer Leitfaden unter `site/blog/` (nur belegte Inhalte).
- **Wettbewerb:** Zwei bis drei vergleichbare Server (z. B. die bei Glama als verwandt gezeigten) ansehen: Was können sie, wie sind sie bewertet, was fehlt DutyKit? Daraus höchstens eine Verbesserung pro Lauf ableiten.
- **Messung:** Aufrufe aus `/health` (Feld `nutzung`, mit User-Agent `DutyKit-Pruefagent/1.0` abrufen). Seitenaufrufe der Website stehen im Feld `seiten` (Zählbild `/mcp/z.gif`, speichert nur Tag, Seitenname und Zahl; keine IP-Adresse, kein Cookie). Jede neue Seite unter `site/` braucht genau ein Zählbild (Test prüft das).
- **Glama-Release:** Läuft von allein. Ändert sich `version` in `server.json` auf `main`, legt der Workflow `github-release.yml` ein GitHub-Release an; Glama (Auto-Release eingeschaltet) baut und veröffentlicht daraufhin selbst. Nach einer Versionsänderung im nächsten Lauf prüfen, ob das Abzeichen bzw. die Glama-Seite die neue Version zeigt; wenn nicht, im Bericht unter „Braucht Sie“ nennen (Anmeldung bei Glama geht nur per E-Mail-Code an den Inhaber).

## Wochenbericht
Datei `betrieb/berichte/JJJJ-KWnn.md` im Pull Request des Laufs (nach dem Merge auf `main`), höchstens eine Bildschirmseite, einfache deutsche Sätze, in dieser Reihenfolge:
1. **Zahlen:** Aufrufe der Woche ohne Prüfsonden, Vergleich zur Vorwoche, Aufrufe je Tool, Prüfsonden getrennt; Stand je Verzeichnis in einer Zeile.
2. **Erledigt diese Woche.**
3. **Geplant für nächste Woche.**
4. **Braucht Sie:** nur, was ohne den Inhaber nicht geht, je Punkt ein Satz mit Ort und Wirkung. Im Normalfall leer.

Zustellung: Den Bericht per Mail an die Adresse des Inhabers senden (Mail-Werkzeug per ToolSearch nach `send_email` bzw. `send_message` suchen; nur an den Inhaber selbst, Betreff „DutyKit Wochenbericht KWnn“). Fehlt ein Mail-Werkzeug, genau eine PushNotification mit den drei wichtigsten Zahlen und dem Link zum Pull Request. Den Bericht zusätzlich vollständig als Abschlussnachricht ausgeben.

## Backlog (nach Wert)

### Auftrag des Inhabers vom 09.12.2026 (zuerst, ein Punkt je Freitag, in dieser Reihenfolge)
Ziel: Bis Januar gibt es echte Datenpunkte, an denen sich entscheiden lässt, was wirkt.

1. **Echte Nutzer statt Aufrufe.** (Erledigt am 11.12.2026: `/health` zeigt unter `aufrufer` die unterschiedlichen Aufrufer je Tag und Werkzeug.) Je Tag und Werkzeug zählen, wie viele unterschiedliche Aufrufer es waren. Kennung: Hash aus IP-Adresse, User-Agent und einem Zufallswert, der jeden Tag um Mitternacht UTC neu gewürfelt und nie gespeichert wird. Kennungen liegen nur im Arbeitsspeicher; auf die Platte kommt nur die Zahl je Tag. `/health` zeigt die Zahl neben den Aufrufen. Prüfsonden und der Prüfagent zählen nicht mit. Mit Tests. Datenschutzseite um einen kurzen, zutreffenden Absatz ergänzen.
2. **Woher kommen Besucher, und an welchem Tag.** (Stand 18.12.2026: (b) erledigt, `/health` zeigt unter `seiten.je_tag` die Tagessummen. (a) gebaut am 18.12.2026: `site/dk.js` meldet die Domain der verweisenden Seite an `/mcp/h`, `/health` zeigt sie unter `herkunft`. Pull Request 43 (`script-src 'self'`) am 18.12.2026 gemergt; die Regel ist seit spätestens 21.12.2026 live. Bis 21.12., 06:30 UTC noch keine Herkunft gemeldet.) (a) Herkunft je Seitenaufruf zählen: nur die Domain der verweisenden Seite, nie die volle Adresse, nie eine IP. Zuerst den Weg über das Zählbild gehen (kein Eingriff in `deploy/`). Geht es nur über das Caddy-Log, bleibt der Pull Request offen (geschützter Pfad). (b) `/health` zeigt Seitenaufrufe je Tag der letzten 28 Tage. Der Wochenbericht nennt dann: Herkunft nach Domain, und Donnerstag plus Freitag im Vergleich zu den übrigen Tagen.
3. **Klarer nächster Schritt auf der Website.** (Erledigt am 18.12.2026 ohne Skript: Kasten „Next step“ mit Verbindungsbefehl, gezähltem Link `/mcp/k` und Kontakt per Mail; `/health` zeigt die Klicks unter `klicks`. Kopierknopf gebaut am 18.12.2026 in `site/dk.js`, Klicks darauf unter `kopien` in `/health`; live seit spätestens 21.12.2026. Seit 21.12.2026 zählen Klicks nur, wenn der Browser sie als vom Menschen ausgelöst meldet; bis dahin zählten Crawler mit.) Startseite und jeder Leitfaden bekommen genau einen deutlichen nächsten Schritt (zum Beispiel „In einer Minute verbinden“ mit Kopierknopf für die Adresse, dazu Kontakt per Mail). Klicks darauf zählen wie Seitenaufrufe, ohne IP und Cookie. Der Wochenbericht nennt Seitenaufrufe und Klicks nebeneinander.
4. **Gesetzestexte als Abzug im Repo.** (Stand 25.12.2026: begonnen. `quellen/quellen.json` führt den koordinierten Text der Loi TVA Luxemburg (Stand 01.01.2025) mit Quelle, Abrufdatum und Prüfsumme; Test prüft das Format. Die PDF liegt nicht im Repo, weil sie laut Deckblatt nur zu nicht kommerziellen Zwecken wiedergegeben werden darf; Entscheidung des Inhabers offen. `lu-franchise-tva` am Mémorial geprüft. Frankreich: legifrance HTTP 403; Belgien: ejustice „Request Rejected“.) Ordner `quellen/` mit den konsolidierten amtlichen Texten, die sich nicht zuverlässig live abrufen lassen (zuerst: Luxemburg Loi TVA, dann Frankreich und Belgien). Je Datei: amtliche Quelle, Abrufdatum, Prüfsumme. Erneuern am ersten Montag jedes Monats. Der Agent prüft Einträge gegen den Abzug. Beschaffung: amtliche Datei-Downloads und offene Datenangebote der Staaten versuchen (keine Sperren umgehen, keine Bildabfragen lösen). Lässt sich ein Text nicht beschaffen, steht unter „Braucht Sie“, welche Datei der Inhaber von welcher Adresse herunterladen und in `quellen/` ablegen soll. Danach sind die Punkte unter „Wartet auf Punkt 4“ wieder offen.

**LinkedIn-Entscheidung:** Sobald vier Wochenberichte Tageswerte enthalten, steht im Bericht ein Satz: Muster an Donnerstag und Freitag erkennbar, ja oder nein. Bei nein schlägt der Agent vor, den DutyKit-Donnerstag im Auftrag „LinkedIn-Post PontoIt“ zurückzufahren (diesen Auftrag ändert der Inhaber, nicht der Agent).

### Wartet auf Punkt 4
1. LU-Einträge mit gesicherter legilux-Quelle: RCS und RBE (27.11.2026) und Überwachung von Beschäftigten mit CNPD-Verfahren (04.12.2026) sind im Katalog. Rechnungsangaben: seit 25.12.2026 nicht mehr blockiert, der koordinierte Text der Loi TVA (Stand 01.01.2025) ist abrufbar; verbindlich bleibt der Wortlaut im Journal officiel.
2. FR und BE (Kataloglücke laut README). Stand 04.12.2026 blockiert: legifrance.gouv.fr antwortet mit HTTP 403, ejustice.just.fgov.be verlangt eine Bildabfrage. Bei jedem Freitagslauf kurz erneut prüfen.
3. `rechnung_vorpruefen` für LU. Blockiert aus demselben Grund wie die Rechnungsangaben in Punkt 1.
4. Stripe-Webhook für Schlüsselvergabe (nur vorbereiten, nicht aktivieren). Berührt `billing.py` (geschützter Pfad): der Pull Request dazu bleibt offen und geht über „Braucht Sie“.

## Automatische Auslieferung
- Registry: `.github/workflows/publish-registry.yml` veröffentlicht `server.json` bei Änderung auf `main` (GitHub OIDC).
- Server: `deploy/auto-update.sh` läuft per systemd-Timer alle 10 Minuten auf dem Server, holt `main`, liefert aus, prüft `/health` und rollt bei Fehler zurück (Log `/var/log/dutykit-update.log`). Einmalig installiert mit `deploy/install-auto-update.sh`. Heißt: Was auf `main` landet, geht live – deshalb nur nach grüner CI mergen.

## Entscheidungen des Inhabers (offen)
- Zeitpunkt für Billing und Preise (Entwurf in `angebot.json`: Gratis 20/Tag, Credits 10 € für 1.000, Pro 29 €/Monat für 10.000, jeweils netto).
- Umsatzsteuer: Stripe allein erledigt sie nicht. Entscheiden: Stripe + Stripe Tax + eigene OSS-Meldung (mit Steuerberater) oder Merchant of Record (z. B. Paddle, Lemon Squeezy).
