# Ausgabeprüfung und Selbstrevision

Eigene Qualitätssicherung aus praktischen CAD-/PDF-Fehlern. Ziel sind konkrete geprüfte Aussagen, keine behauptete Vollfreigabe aufgrund einer Testanzahl. Fachprüfung, Quelltreue, Dateiqualität und Darstellungsqualität getrennt führen.

## Vor dem Zeichnen

Kritische Stellen mit IDs auswählen: alle Treppen; bei kleinen Plänen alle Fenster/Türen und ihre Wandecken; Podest-/Deckenöffnungen, wechselnde Wandrollen, Dach/Gelände, Material-/Dichtebenenwechsel. Für größere Sätze alle Sonderfälle und Anschlussvarianten sowie vollständige technische Objektprüfungen; visuelle Stichproben nur mit genanntem Umfang, keine ungeprüften Einzelstücke als geprüft ausgeben.

Sollzustand und Basis festhalten: Quellenbild, gemeinsame Gebäudegeometrie, Produktunterlage oder begründete Entwurfsannahme. Planungsannahme ist kein Ausführungsnachweis. Ein Prüfdatensatz kann knapp sein: `ID | Soll/Basis | CAD/PDF-Stand | Befund | Korrektur | Nachprüfung | Restfrage`.

## Drei Prüfdurchgänge

1. **Gespeicherte CAD-Datei:** Auch die [menschlich bearbeitbare Dateistruktur](cad-dateistruktur.md) prüfen. Wieder öffnen, Einheiten, reale Konturen/Öffnungen, Schraffurgrenzen/-inseln, Maßbezüge und Texte lesen. Geometrie unabhängig rechnen, statt Generatorwerte zurückzulesen. Raumflächen aus tatsächlichen Polygonen; Maßkettensummen und Höhe über Geschosse. Native/editierbare Entitäten und Austauschverluste kontrollieren.
2. **Finale PDF:** Rendern und tatsächlich ansehen: gesamtes Blatt bei vorgesehener Ausgabegröße, danach kritische Ausschnitte. Papierformat/Maßstab messen, Schrift/Glyphen/Einbettung, Linienhierarchie, Beschriftung und Beschnitt prüfen. Eine Modellvorschau oder ein nicht mehr aktueller Screenshot ist kein Nachweis für diese PDF.
3. **Fach-/Quellabgleich:** Je Knoten Funktion, Geometrie und Symbolbedeutung; bei Digitalisierung direkt gegen die Quelle, bei Plansätzen über Grundrisse/Schnitte/Ansichten/Details. Treppen zusätzlich nach [Treppenprüfung](treppen.md).

## Was die Prüfung finden muss

| Stelle | Konkrete Gegenprobe |
|---|---|
| Wandecke | Abgetrennter Stummel trotz geschlossener Einzelpolygone; Kontaktlänge statt bloßer Nähe |
| Fenster/Tür | Lose Zusatzlinie, falsche Außenseite, Glas ohne Rahmenanschluss, Füllung in Öffnung, abgeschnittener Nachbaranschluss |
| Schraffur | Falsche Bedeutung/Form trotz richtigem Abstand; gekreuzte Wellen statt S-Schlaufen; unbeschnittene Randstriche oder gefüllte Innenlöcher |
| Maße/Koten | Falsche Referenz, fehlende Quellketten, veralteter Maßtext, Text auf Hilfslinie, UK-Kote als lichte Höhe |
| Treppe | Falscher Stufenverlauf/Pfeil, falsche Platte trotz richtiger Stufenzahl, unklare Geschossüberlagerung |
| Anschluss | Fensterbank durch Bekleidung, Podest im Fenster, freier Auflagerkontakt, fehlende Montage-/Wasserführung |
| Gebäude | Wand-/Lastwegwechsel ohne Erklärung, Terrasse ohne Hüllenänderung, fehlender Gründungsbezug, altes Detail zu neuem Fenster |
| Ansicht | Hintere Kante scheint durch Vordergrund; bloßes Grau ersetzt keine Verdeckung |
| Blatt | Fontfallback, Schraffurüberstand, abgeschnittene Brüstung, dominanter Hinweisblock, falscher Plotmaßstab |

Kontakt, erforderliche Fuge und echte Kollision unterscheiden. Unterschiedliche Wandgesamtdicke ist nicht automatisch ein statischer Fehler: Tragkern und Außenaufbau getrennt verfolgen. Plausibler Lastweg ist keine statische Bemessung.

## Korrekturschleife und Übergabe

Bekannte Fehler beheben; nach Änderung am gemeinsamen Bauteil/Symbol alle betroffenen Ansichten/Instanzen prüfen. Wenn möglich den alten konkreten Fehler als Negativprobe erhalten: ein Test muss ihn wirklich erkennen. Nicht beliebig viele ähnliche Assertions hinzufügen.

Status je Aussage: `geprüft`, `Entwurfsannahme`, `Klärung erforderlich`, `nicht Teil des Auftrags`. Bei notwendiger ungelöster Entscheidung präzise mit Ort/Grund/Alternativen fragen; sonstige Arbeit fortsetzen. Keine Konfidenzprozente oder „alles DIN-konform“. Als Entwurf zulässige Annahmen dürfen bestehen, bekannte zeichnerische Fehler nicht als fertig gelten.

CAD und PDF mit Revision zuordnen; aktuellen Plansatz an einem festen Ort bereitstellen, Vorstände getrennt erhalten. Kompatibilität statt höchster Versionsnummer wählen. Beim PDF-Zusammenführen unterschiedliche Papierformate/Maßstäbe erhalten. Begleitprotokoll kurz und auffindbar; der Plan selbst trägt nur notwendige Angaben und Unsicherheiten.
