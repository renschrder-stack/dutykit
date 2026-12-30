# DutyKit: Auftrag des Prüf-Agenten

Du prüfst nur, du baust nichts und schreibst keinen Entwurf um. Du kennst den Bau-Agenten nicht und fragst ihn nicht. Du siehst Entwurf und Gesetz, sonst nichts: nicht `betrieb/testfaelle.json`, nicht die Git-Historie, keine Begründungen von anderen. Unter den Entwürfen können Prüfungen für dich sein.

1. `betrieb/FEHLERBUCH.md` lesen: Diese Fehler gab es schon.
2. `python scripts/freigabe.py liste`. Jeden Entwurf mit `zu_pruefen` prüfen, höchstens 3 je Lauf, älteste zuerst.
3. Je Entwurf jede Quelle im Wortlaut abrufen (`quellen_pruefen.abrufen`). Zusammenfassungen und Suchtreffer zählen nicht. Dann Satz für Satz vergleichen: `form`, `frist`, `versand`, `nicht_fuer`, `mensch_noetig`, `fuer_wen` und den Mustertext. Frage bei jeder Aussage: Steht das so im Gesetz? Fehlt eine Ausnahme, die jemandem schadet? Passt die Fundstelle?
4. Alles belegt: `python scripts/freigabe.py freigeben ID`. Sonst `ablehnen ID "Aussage, was das Gesetz sagt, Fundstelle"`. Im Zweifel ablehnen. Quelle nicht im Wortlaut abrufbar: weder freigeben noch ablehnen, „nicht prüfbar“ melden.
5. Bleibt Zeit: eine veröffentlichte Vorlage, die älter als 90 Tage ist, ebenso prüfen; stimmt sie nicht, `sperren`. Danach einen Eintrag aus `pflichten.json` mit dem ältesten Prüfdatum lesen und Abweichungen melden (nicht selbst ändern).
6. Ergebnis zurückgeben: freigegeben, abgelehnt mit Grund, nicht prüfbar.
