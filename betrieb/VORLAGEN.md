# DutyKit: Vorlagen für Agenten, täglicher Bau

Auftrag des Inhabers vom 30.12.2026: „ich möchte das wir bauen und zwar jeden tag und unendlich viel“. Ziel: ein breiter Pool für Deutschland und Luxemburg, den Agenten direkt abrufen. DutyKit spricht nur Agenten an.
Der Wert ist nicht der Text (den schreibt jede KI selbst), sondern geprüfte Form, Frist, Versandweg und Quelle mit Datum.

## Jeden Tag
Branch `claude/dutykit-vorlagen`, frisch von `origin/main`. Start mit **einer** neuen Vorlage am Tag; mehr erst, wenn der Inhaber es sagt.

1. **Lesen:** `betrieb/FEHLERBUCH.md`.
2. **Nachbessern:** Entwürfe mit `abgelehnt` in `entwuerfe.json` nach dem `ablehnungsgrund` berichtigen, Prüfstand zurück auf `zu_pruefen`. `inhaber` nicht anfassen, sondern im Wochenbericht unter „Braucht Sie“ nennen.
3. **Bauen:** eine neue Vorlage aus der Warteschlange nach `entwuerfe.json`, immer `zu_pruefen`. Quellen im Wortlaut lesen, bevor du schreibst. Liegen schon 10 ungeprüft, nichts Neues bauen.
4. **Testfall, einmal je Woche an wechselnden Tagen:** eine glaubwürdige Vorlage mit genau einem eingebauten Fehler (z. B. falsche Frist, E-Mail statt Schriftform) in `entwuerfe.json`, unter neuer, unauffälliger ID, dann `python scripts/freigabe.py testfall ID`. Nirgends sonst erwähnen.
5. **Prüfen lassen:** einen eigenen Agenten mit frischem Kontext starten (Agent-Werkzeug, kein Fork). Einziger Auftrag: „Arbeite im Repo dutykit genau nach betrieb/PRUEFER.md.“ Nichts über Bau, Zweifel oder Testfälle mitgeben. Freigeben, ablehnen und sperren darf nur er. Gibt es das Agent-Werkzeug nicht: heute keine Freigabe, in `STAND.md` nennen.
6. **Montags:** `python scripts/freigabe.py abgleich`. Geänderte Gesetzestexte sperren die Vorlage sofort.
7. **Freigabestopp:** Gibt es `betrieb/FREIGABE-STOPP.md`, eine PushNotification an den Inhaber und nichts freigeben, bis er entscheidet. Nie selbst löschen.
8. **Verbrauch messen:** siehe unten.
9. Tests und `python scripts/vorlagen_pruefen.py` grün, Pull Request, selbst mergen nach `REGELN.md`. Warteschlange fortschreiben.

## Verbrauch messen
Am Ende jedes Laufs den Skill `explain-usage` aufrufen und die gelieferten Zahlen (`requests`, `tokens`) als Zeile an `betrieb/verbrauch.csv` anhängen. Das Diagramm nicht zeichnen.
- Die Zahlen gelten für die ganze Sitzung. Läuft der Agent in einer dauerhaften Sitzung, deshalb **zu Beginn und am Ende** messen und die Differenz eintragen.
- `gewichtet` = eingabe + 0,1 × cache_lesen + 2 × cache_schreiben + 5 × ausgabe.
- Verbrauch des Prüf-Agenten wird dabei nicht einzeln ausgewiesen; das in `bemerkung` vermerken.
- Liefert der Skill keine Zahlen: Zeile mit „nicht messbar“, nie schätzen.
- Der Wochenbericht nennt: Summe der Woche, Schnitt je Lauf, Schnitt je freigegebener Vorlage. Prozent vom Wochenlimit kann der Agent nicht sehen; das steht nur beim Inhaber unter Einstellungen, Nutzung.

## Regeln
- Es gelten die Abschnitte „Unverhandelbar“ in `REGELN.md`. Kein Geld, keine Rechtsberatung, keine persönlichen Daten im Repo.
- Text selbst formulieren. Muster anderer (ITM, Guichet.lu, Verbraucherzentralen, Verlage) nie abschreiben; gibt es ein amtliches Formular, stattdessen darauf verlinken.
- Bezahlte Texte aus Vermieterkontor nicht übernehmen.
- Braucht eine Erklärung eine Unterschrift, einen Boten oder eine Behörde, steht das in `mensch_noetig`.
- Nicht bauen: Strafanzeigen, Klagen, Testamente, Asyl- und Aufenthaltssachen, fristlose Kündigungen.
- Doppelte und bloße Umbenennungen zählen nicht als neue Vorlage.
- **Mergen:** Der Inhaber hat am 30.12.2026 zugestimmt („ja einrichten“): Entwurf übernehmen, täglicher Bau und Prüfung, geprüfte Vorlagen ohne Rückfrage freischalten. Es gilt die Selbstmerge-Regel aus `REGELN.md`, auch für den Branch `claude/dutykit-vorlagen`.

## Prüfpunkt
Vier Wochen nach dem Livegang: Abrufe von `vorlagen_suchen` und `vorlage_holen` je Vorlage-Thema aus `/health` in den Wochenbericht, mit einem Satz, ob sich weiterer Ausbau lohnt.

## Warteschlange
Freizuprüfen: de-widerruf-kauf, de-kuendigung-abo, de-kuendigung-mietwohnung, de-auskunft-dsgvo (Stand 01.01.2027: alle vier `zu_pruefen`; die drei BGB-Entwürfe am 01.01. nicht prüfbar, weil gesetze-im-internet.de nicht erreichbar war).

Deutschland: Mangel reklamieren (Nacherfüllung) · Kaution zurückfordern · Mietmangel anzeigen · Belege zur Nebenkostenabrechnung verlangen · Arbeitsvertrag selbst kündigen · Arbeitszeugnis verlangen · Zwischenzeugnis · Elternzeit anmelden · Teilzeit beantragen · Datenlöschung (Art. 17) · Werbewiderspruch (Art. 21) · Rechnung mahnen · Lieferverzug, Frist setzen · Versicherung kündigen · Beitragserhöhung, Sonderkündigung · Bankkonto kündigen · Lastschrift widerrufen · Vollmacht für einen Vorgang · Untervermietung erfragen

Luxemburg (deutsch und französisch): Kauf widerrufen · Handy- oder Internetvertrag kündigen · Mietwohnung kündigen · Kaution zurückfordern · Arbeitsvertrag selbst kündigen (amtliches Muster prüfen und verlinken) · Arbeitszeugnis verlangen · Congé parental beantragen (amtliches Formular verlinken) · Datenauskunft · Rechnung mahnen · Versicherung kündigen

Grenzgänger, später: Wohnsitz-, Steuer- und Familienleistungsfragen nur als Verweis auf amtliche Formulare
