# DutyKit: Vorlagen für Agenten, täglicher Bau

Auftrag des Inhabers vom 30.12.2026: „ich möchte das wir bauen und zwar jeden tag und unendlich viel“. Ziel: ein breiter Pool für Deutschland und Luxemburg, den Agenten direkt abrufen. DutyKit spricht nur Agenten an.
Der Wert ist nicht der Text (den schreibt jede KI selbst), sondern geprüfte Form, Frist, Versandweg und Quelle mit Datum.

## Jeden Tag (Branch `claude/dutykit-vorlagen`)
1. Branch holen, `origin/main` hineinmergen.
2. **Zuerst freiprüfen:** bis zu 3 Vorlagen mit `zu_pruefen` in `vorlagen.json`. Jede Quelle im Wortlaut abrufen (`scripts/quellen_pruefen.py` zeigt die Abrufwege), jede Aussage in `form`, `frist`, `versand`, `nicht_fuer` daran vergleichen, Fehler berichtigen. Nur dann `belegt`, Datum von heute und je Quelle `sha256` des abgerufenen Wortlauts; `anmerkung` entfernen oder auf echte Einschränkungen kürzen. Quelle nicht im Wortlaut abrufbar: bleibt `zu_pruefen`. Eine Zusammenfassung zählt nicht.
3. **Dann neu bauen:** bis zu 3 neue Vorlagen aus der Warteschlange, von oben nach unten. Sind schon 10 ungeprüft, nichts Neues bauen, sondern nur freiprüfen.
4. Belegte Vorlagen, die älter als 90 Tage sind, erneut vergleichen (nach 120 Tagen liefert der Server sie nicht mehr aus).
5. Tests und `python scripts/vorlagen_pruefen.py` grün, committen, pushen, Warteschlange unten fortschreiben.

## Regeln
- Es gelten die Abschnitte „Unverhandelbar“ in `REGELN.md`. Kein Geld, keine Rechtsberatung, keine persönlichen Daten im Repo.
- Text selbst formulieren. Muster anderer (ITM, Guichet.lu, Verbraucherzentralen, Verlage) nie abschreiben; gibt es ein amtliches Formular, stattdessen darauf verlinken.
- Bezahlte Texte aus Vermieterkontor nicht übernehmen.
- Braucht eine Erklärung eine Unterschrift, einen Boten oder eine Behörde, steht das in `mensch_noetig`.
- Nicht bauen: Strafanzeigen, Klagen, Testamente, Asyl- und Aufenthaltssachen, fristlose Kündigungen.
- Doppelte und bloße Umbenennungen zählen nicht als neue Vorlage.
- **Mergen:** Dieser Pull Request wird erst nach dem ausdrücklichen Ja des Inhabers gemergt (berührt auch `deploy/Dockerfile`). Hat er es gegeben, steht es hier mit Datum; danach gilt die Selbstmerge-Regel aus `REGELN.md` auch für Vorlagen. Stand: **noch nicht freigegeben**.

## Prüfpunkt
Vier Wochen nach dem Livegang: Abrufe von `vorlagen_suchen` und `vorlage_holen` je Vorlage-Thema aus `/health` in den Wochenbericht, mit einem Satz, ob sich weiterer Ausbau lohnt.

## Warteschlange
Freizuprüfen: de-widerruf-kauf, de-kuendigung-abo, de-kuendigung-mietwohnung.

Deutschland: Mangel reklamieren (Nacherfüllung) · Kaution zurückfordern · Mietmangel anzeigen · Belege zur Nebenkostenabrechnung verlangen · Arbeitsvertrag selbst kündigen · Arbeitszeugnis verlangen · Zwischenzeugnis · Elternzeit anmelden · Teilzeit beantragen · Datenauskunft (Art. 15 DSGVO) · Datenlöschung (Art. 17) · Werbewiderspruch (Art. 21) · Rechnung mahnen · Lieferverzug, Frist setzen · Versicherung kündigen · Beitragserhöhung, Sonderkündigung · Bankkonto kündigen · Lastschrift widerrufen · Vollmacht für einen Vorgang · Untervermietung erfragen

Luxemburg (deutsch und französisch): Kauf widerrufen · Handy- oder Internetvertrag kündigen · Mietwohnung kündigen · Kaution zurückfordern · Arbeitsvertrag selbst kündigen (amtliches Muster prüfen und verlinken) · Arbeitszeugnis verlangen · Congé parental beantragen (amtliches Formular verlinken) · Datenauskunft · Rechnung mahnen · Versicherung kündigen

Grenzgänger, später: Wohnsitz-, Steuer- und Familienleistungsfragen nur als Verweis auf amtliche Formulare
