# LinkedIn-Beitrag: Ablauf

**Außer Kraft seit 11.12.2026.** Der DutyKit-Agent schreibt und mailt keine LinkedIn-Beiträge mehr. Die Seite PontoIt bespielt allein der Auftrag „LinkedIn-Post PontoIt“ im Repo `pontoit-betrieb`; der DutyKit-Beitrag ist dort der Donnerstag (`auftraege/linkedin-donnerstag-dutykit.md`). Der folgende Ablauf steht nur noch zur Nachvollziehbarkeit hier.

Montags. Ein Beitrag pro Woche als Themenblock für die LinkedIn-Seite „PontoIt“. Seit 24.11.2026 wird nichts mehr eingeplant oder veröffentlicht: Postiz ist gekündigt, eine direkte LinkedIn-Anbindung gibt es vorerst nicht. Der Agent schreibt den Text und mailt ihn dem Inhaber; René veröffentlicht ihn von Hand, donnerstags 09:15 Uhr (Luxemburg), über die Seite „PontoIt“.

1. **Thema wählen:** `themenplan.md` lesen. Vorrang hat eine Gesetzes- oder Katalogänderung der letzten 14 Tage (`KATALOG-AENDERUNGEN.md`), sonst das nächste Thema aus dem Vorrat. Vorher die Dateien der letzten vier Wochen in `betrieb/linkedin/` ansehen und fehlende Themen unter „Bereits entworfen“ nachtragen. Kein Thema doppelt.
2. **Belegen:** Die Primärquelle der Kernaussage in diesem Lauf abrufen und jede Aussage am Wortlaut prüfen. Nicht belegbar heißt: nicht schreiben. Keine Quelle erreichbar: anderes Thema. Geht keines: nichts mailen, im Bericht nennen.
3. **Schreiben:** Skills `schreibstil-rene` (auch `references/belegstellen.md`) und danach `humanize-writing` laden. 120 bis 220 Wörter, Regeln aus `themenplan.md`. Letzte Zeile: „Entstanden mit KI-Unterstützung.“
4. **Ablegen:** Text als `betrieb/linkedin/JJJJ-MM-TT.md` (Kopf: Thema, Quellen mit Abrufdatum, Status). In `themenplan.md` unter „Bereits entworfen“ eine Zeile ergänzen. Geht mit dem Pull Request des Laufs nach `main`.
5. **Mailen:** Den fertigen Text an den Inhaber senden. Betreff: „LinkedIn Do TT.MM.: Thema – Text zum Veröffentlichen über PontoIt“. Im Mailtext nur der Beitrag, jeder Absatz einzeln, letzte Zeile „Entstanden mit KI-Unterstützung.“ Nichts in Postiz tun, keine LinkedIn-Anmeldung versuchen. Versand mit der Antwort des Mail-Werkzeugs prüfen; sonst im Bericht „Mail nicht gesendet“ mit dem Fehler.
6. **Berichten:** Thema in den Wochenbericht, mit „gemailt ja/nein“.

Grenzen: Nie selbst bei LinkedIn veröffentlichen. Die Postiz-Anbindung kommt nur zurück, wenn René es ausdrücklich sagt.
