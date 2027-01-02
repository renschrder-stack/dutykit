# Änderungsprotokoll des Katalogs

Öffentlich geführt, damit nachvollziehbar ist, wann und warum sich Aussagen geändert haben. Neueste zuerst.

## 2027-01-02
- **Korrektur `eu-dsgvo-verzeichnis`:** Der Eintrag nannte als Bedingung für die Ausnahme (weniger als 250 Beschäftigte), die Verarbeitung sei „nicht nur gelegentlich“. Das ist falsch herum: Die Ausnahme gilt nur, wenn die Verarbeitung **nur gelegentlich** erfolgt, kein Risiko birgt und weder besondere Datenkategorien (Art. 9 Abs. 1) noch Daten über Straftaten (Art. 10) betrifft. Die deutsche Fassung von Art. 30 Abs. 5 ist hier missverständlich; die englische und französische Fassung sind eindeutig (alle drei über Cellar gelesen). Ergänzt: Art. 10. Der Fehler stand seit 08.11.2026 im Katalog. Gefunden im Prüflauf der Vorlagen.

## 2027-01-01
- **Präzisierung `eu-dsgvo-information`:** Art. 13 DSGVO am Wortlaut (über Cellar) geprüft, Prüfsumme unverändert. Ergänzt: Vertreter des Verantwortlichen (Abs. 1 lit. a), Information vor Weiterverarbeitung zu einem anderen Zweck (Abs. 3), Ausnahme, wenn die Person die Informationen schon hat (Abs. 4). Hinweis kam aus dem Prüflauf der Vorlagen.
- **Neu `lu-rechnung`:** Pflichtangaben auf Rechnungen in Luxemburg nach Art. 63 Abs. 8 Loi TVA, dazu die vereinfachte Rechnung nach Abs. 10 (unter anderem bis 100 € und für Unternehmer in der Franchise). Geprüft am koordinierten Text der Steuerverwaltung (Stand 01.01.2025, Abzug nach `quellen/quellen.json`, Prüfsumme unverändert seit 25.12.2026). Nicht verbindliche Fassung; Änderungen nach dem 20.12.2024 sind nicht geprüft. Der Katalog hat jetzt 27 Einträge.

## 2026-12-29
- **Quellenabgleich umgebaut (Wunsch des Inhabers):** EUR-Lex-Quellen werden jetzt über Cellar abgerufen, die Schnittstelle des Amts für Veröffentlichungen der EU (gleicher amtlicher Text, gleiche Prüfsumme). EUR-Lex selbst sperrt automatische Abrufe nach dem ersten Aufruf. Für 11 deutsche Quellen (PAngV §§ 2, 3, 4, 11; DDG § 5; UStDV § 34a; VerpackDG §§ 6, 7, 9; BFSG §§ 1, 3) gibt es eine Ersatzprüfung im Rechtsinformationsportal des Bundes (BMJ, Testphase), jeweils nach Lesen des Portaltextes; PAngV und DDG stimmten Wort für Wort mit gesetze-im-internet.de überein.
- **Quellenabgleich:** 26 Quellen unverändert (6 über Cellar, 10 über das Bundesportal), 1 Abweichung (geklärt, nächste Zeile), 10 nicht prüfbar (gesetze-im-internet.de von dieser Umgebung aus nicht erreichbar; der Proxy der Umgebung meldete „Tunnel geschlossen“).
- **Abweichung § 14 UStG, geklärt:** Das Jahressteuergesetz 2026 (BGBl. 2026 I Nr. 408, Art. 13 Nr. 2, in Kraft 23.12.2026) ersetzt in § 14 Abs. 7 Satz 2 den Verweis „Absatz 2 Satz 2“ durch „Absatz 2 Satz 5“. `de-rechnung` stützt sich auf Abs. 4; der ist nicht geändert. Eintrag inhaltlich unverändert. Neue Prüfsumme (dann nur auf Abs. 4) folgt, sobald die Seite abrufbar ist.
- **Ebenfalls festgestellt:** Die UStDV wurde durch Art. 17 desselben Gesetzes geändert. § 34a UStDV (Grundlage von `de-kleinunternehmer`) entspricht im Bundesportal dem Stand des Leitfadens vom 16.12.2026 (sechs Angaben, inklusive Kleinunternehmer-Identifikationsnummer).

## 2026-12-28
- **Quellenabgleich:** 12 Quellen unverändert, 0 Abweichungen, 25 nicht prüfbar (6 EUR-Lex ohne Inhalt, 19 Seiten von gesetze-im-internet.de mit Verbindungsabbruch, auch nach einer zweiten Runde mit fünf Versuchen je Seite). Alle luxemburgischen Quellen waren abrufbar.
- **Gegenprüfung am Wortlaut, Inhalt unverändert:** `lu-anbieterinfo` (Art. 5 Loi du 14 août 2000), `lu-rcs` (Art. 1 Loi du 19 décembre 2002), `lu-rbe` (Art. 3 Abs. 1 und Art. 4 Abs. 1 Loi du 13 janvier 2019), jeweils an der Urfassung im Journal officiel.

## 2026-12-25
- **`lu-franchise-tva` am Wortlaut geprüft und präzisiert:** Art. 57bis der Loi TVA in der Fassung der Loi du 20 décembre 2024 (Journal officiel, Mémorial A Nr. 574, in Kraft 01.01.2025). Neu belegt ist der Pflichtvermerk auf Rechnungen: „TVA non applicable – Article 57bis de la loi modifiée du 12 février 1979“ (Abs. 5). Dazu die Toleranz von 10 % genauer (Abs. 6) und die Möglichkeit, die Franchise zu beantragen (Abs. 7). Die Angabe „vorher 35.000 €“ ist entfallen, weil sie nicht gegen den Text geprüft war. Quelle ist jetzt das Gesetz im Journal officiel statt der FAQ der Steuerverwaltung; neue Prüfsumme auf Art. 57bis.
- **Neu `quellen/quellen.json`:** koordinierter Text der Loi TVA der Steuerverwaltung (Stand 01.01.2025) mit Adresse, Abrufdatum und SHA-256. Die Datei selbst liegt nicht im Repo (siehe Anmerkung dort).

## 2026-12-21
- **Quellenabgleich:** zwei Durchläufe wegen vieler Verbindungsabbrüche zu gesetze-im-internet.de. Zusammen: 27 Quellen unverändert, 0 Abweichungen, 8 nicht prüfbar (sechs EUR-Lex ohne Inhalt, dazu § 14 GewO und § 4 PAngV mit Verbindungsabbruch in beiden Durchläufen; § 4 PAngV wurde von Hand am Wortlaut gelesen und stimmt).
- **Gegenprüfung am Wortlaut, Inhalt unverändert:** `de-widerrufsbelehrung` (§ 312g Abs. 1–2, § 355 Abs. 2 BGB, Art. 246a § 1 Abs. 2 EGBGB), `de-preisangabe` (§§ 2 Nr. 3, 3, 4, 11 PAngV), `de-widerrufsfunktion` (§ 356a BGB), `de-werbung` (§ 7 Abs. 2 und 3 UWG), `de-impressum` (§ 5 Abs. 1 DDG).
- **Präzisierung `lu-niederlassung`:** Art. 1 und Art. 3 der Loi du 2 septembre 2011 am Wortlaut der Urfassung im Journal officiel geprüft. Art. 1 nennt neben Handel, Handwerk und freien Berufen auch die Industrie; der Eintrag nennt sie jetzt. Neue Prüfsumme auf Art. 1. Spätere Änderungen des Gesetzes sind nicht geprüft.
- **Beobachtet, nicht übernommen:** Mehrere Beratungsseiten berichten, das BMF beanstande für Umsätze aus 2025 und 2026 Papier- oder PDF-Rechnungen nicht, wenn sie bis 30.06.2027 ausgestellt werden (Antwort an den Deutschen Steuerberaterverband vom 03.12.2026, kein Gesetz). Die BMF-Seite war heute nicht abrufbar (HTTP 503). `de-e-rechnung` gibt weiter den Gesetzeswortlaut von § 27 Abs. 38 UStG wieder; Nachprüfung am Mittwoch.

## 2026-12-14
- **Quellenabgleich:** 28 Quellen unverändert, 0 Abweichungen, 6 nicht prüfbar (alle sechs EUR-Lex, kein Abruf). Alle deutschen und luxemburgischen Quellen waren abrufbar.
- **Gegenprüfung am Wortlaut, Inhalt unverändert:** `de-kleinunternehmer` (§ 19 Abs. 1 UStG, § 34a UStDV), `de-verpackungsregister` (§§ 6, 7, 9 VerpackDG), `de-barrierefreiheit` (§ 1 Abs. 3, § 3 Abs. 1 und 3 BFSG), `de-gewerbeanmeldung` (§ 14 Abs. 1 GewO).
- **`de-kleinunternehmer`:** § 34a UStDV hat jetzt eine eigene Prüfsumme und wird beim Quellenabgleich mit überwacht.

## 2026-12-07
- **Quellenabgleich:** 28 Quellen unverändert, 6 nicht prüfbar (alle sechs EUR-Lex, leere Antwort). Eine Abweichung bei § 257 HGB, geklärt (nächste Zeile).
- **Gegenprüfung `de-aufbewahrung`:** Die Prüfsumme der Seite zu § 257 HGB wich ab. Der Eintrag stützt sich auf Absatz 4 und 5; deren Wortlaut wurde am 07.12. abgerufen und stimmt mit dem Eintrag überein (zehn, acht und sechs Jahre; Beginn mit dem Schluss des Kalenderjahres). Ebenfalls am Wortlaut geprüft: § 147 Abs. 3 AO und § 14b Abs. 1 UStG. Welcher andere Teil der Seite sich geändert hat, ließ sich nicht feststellen, weil der frühere Text nicht gespeichert ist. Die Prüfsumme überwacht bei § 257 HGB jetzt nur noch Absatz 4 und 5. Inhalt des Eintrags unverändert.

## 2026-12-04
- **Neu `lu-ueberwachung-beschaeftigte`:** Überwachung von Beschäftigten in Luxemburg (Code du travail Art. L.261-1 in der Fassung von Art. 71 der Loi du 1er août 2018): Vorabinformation der Personalvertretung, Recht auf Vorab-Stellungnahme der CNPD binnen 15 Tagen mit aufschiebender Wirkung. Am Wortlaut der Urfassung geprüft; spätere Änderungen sind nicht geprüft. Der Katalog hat jetzt 26 Einträge.

## 2026-11-30
- **Quellenabgleich:** 27 Quellen unverändert, 0 Abweichungen, 6 nicht prüfbar (alle sechs EUR-Lex, leere Antwort). Alle deutschen und luxemburgischen Quellen waren abrufbar.
- **Gegenprüfung am Wortlaut, Inhalt unverändert:** `de-bestellbutton` (§ 312j BGB), `de-cookie-einwilligung` (§ 25 TDDDG), `de-rechnung` (§ 14 Abs. 4 UStG).

## 2026-11-27
- **Neu `lu-rcs`:** Eintragung im Handels- und Gesellschaftsregister (Loi du 19 décembre 2002, Art. 1), am Wortlaut der Urfassung geprüft.
- **Neu `lu-rbe`:** Eintragung der wirtschaftlich Berechtigten im Registre des bénéficiaires effectifs binnen eines Monats (Loi du 13 janvier 2019, Art. 3 Abs. 1 und Art. 4 Abs. 1), am Wortlaut der Urfassung geprüft.
- Bei beiden sind spätere Änderungen des Gesetzes nicht geprüft; das steht in der Anmerkung des Eintrags. Der Katalog hat jetzt 25 Einträge.

## 2026-11-25
- **Präzisierung `de-impressum`:** § 5 Abs. 1 DDG am Wortlaut geprüft. Der Eintrag sprach von „ladungsfähiger Anschrift“; im Gesetz steht „Anschrift, unter der sie niedergelassen sind“. Der Eintrag folgt jetzt dem Wortlaut und nennt zusätzlich Rechtsform und Vertretungsberechtigten, Aufsichtsbehörde und Wirtschafts-Identifikationsnummer. Prüfsumme unverändert.

## 2026-11-23
- **`lu-anbieterinfo` jetzt belegt:** Art. 5 der Loi du 14 août 2000 relative au commerce électronique am Wortlaut der Urfassung im Journal officiel geprüft (Name, Anschrift, Kontaktdaten mit E-Mail, gegebenenfalls Berufsangaben, Handelsregisternummer, TVA-Nummer, Genehmigung). Spätere Änderungen des Gesetzes sind nicht geprüft; das steht in der Anmerkung des Eintrags.
- **Gegenprüfung `eu-anbieterinfo`:** Art. 5 der Richtlinie 2000/31/EG am Wortlaut geprüft, Inhalt unverändert. Der Eintrag hat jetzt eine Prüfsumme.
- **Gegenprüfung `de-werbung`:** § 7 Abs. 2 und 3 UWG am Wortlaut geprüft, Inhalt unverändert.
- **Quellenabgleich:** 18 Quellen unverändert, 0 Abweichungen, 13 nicht prüfbar (gesetze-im-internet.de antwortete nur auf einen Teil der Abrufe).
- **Gegenprüfung `eu-ki-hinweis`:** Art. 50 Abs. 1 der VO (EU) 2024/1689 am Wortlaut geprüft, Inhalt unverändert. Der Eintrag hat jetzt eine Prüfsumme.

## 2026-11-18
- **Gegenprüfung `de-e-rechnung`:** Die Prüfsumme der Seite zu § 27 UStG wich ab. Der Eintrag stützt sich nur auf Absatz 38; dessen Wortlaut wurde am 18.11. abgerufen und stimmt mit dem Eintrag überein (Fristen 31.12.2026 und 31.12.2027, Umsatzgrenze 800 000 Euro). Ebenfalls am Wortlaut geprüft: § 14 Abs. 1 und 2 UStG, § 33 und § 34a UStDV. Welcher andere Absatz von § 27 sich geändert hat, ließ sich nicht feststellen, weil der frühere Text nicht gespeichert ist. Die Prüfsumme überwacht jetzt nur noch Absatz 38. Inhalt des Eintrags unverändert, Prüfdatum 2026-11-18.
- **Neu in `rechnung_vorpruefen`:** Kleinbetragsrechnung nach § 33 UStDV (Gesamtbetrag bis 250 Euro), gegen den am 18.11. abgerufenen Wortlaut umgesetzt.
- **Quellenabgleich:** 22 Quellen unverändert, 6 nicht prüfbar (EUR-Lex viermal leere Antwort, § 5 DDG und § 257 HGB nicht abrufbar).

## 2026-11-08
- **Korrektur `de-verpackungsregister`:** Der Eintrag nannte § 9 VerpackG. Das Verpackungsgesetz wurde nach Sekundärquellen zum 12.08.2026 durch das Verpackungsrecht-Durchführungsgesetz (VerpackDG) abgelöst. Eintrag jetzt auf §§ 6, 7, 9 VerpackDG gegen den Gesetzestext geprüft.
- **Korrektur `eu-ki-kompetenz`:** Art. 4 AI Act verpflichtete zum „Sicherstellen“ von KI-Kompetenz. Die VO (EU) 2026/1744 (Digital Omnibus on AI) ersetzt das durch „Maßnahmen zur Unterstützung der Entwicklung“ ohne garantiertes Niveau. Gegen den Wortlaut der Änderungsverordnung geprüft.
- **Gegenprüfung `eu-ki-hinweis`:** Art. 50 Abs. 1 AI Act durch die VO (EU) 2026/1744 nicht geändert; Übergangsfrist bis 02.12.2026 gilt nur für Abs. 2.
- **Neu:** `de-widerrufsfunktion` (§ 356a BGB). 10 Einträge von „zu_pruefen“ auf „belegt“.
- **Neu:** automatischer Quellenabgleich per Prüfsumme (`scripts/quellen_pruefen.py`), Tool `katalog_status`.
