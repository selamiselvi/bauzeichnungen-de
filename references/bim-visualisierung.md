# BIM

Methodischer Rahmen; im ersten Skill keine durchgeprüfte BIM-Integration. Werkzeuge zur Laufzeit entdecken, keine BIM-Fähigkeit aus allgemeinen CAD-3D-Befehlen ableiten. Quellen Q42–Q49 und Q57/Q58 in [Quellen](quellen.md).

## BIM

Volumenmodell, semantisches Fachmodell und vereinbarte BIM-Lieferung unterscheiden. Zweck/AIA, Informationsbedarf (Geometrie, alphanumerische Angaben, Dokumentation), BAP/Verantwortung und Empfänger festlegen. Nicht jede Schraube modellieren; passende 2D-Details dürfen ergänzen, müssen zum Modellstand passen.

Einheiten, Ursprung, Lage-/Höhenbezug, Transformation, Geschosse/Räume, Objekt-IDs, Klassifikation und Material-/Eigenschaftsbelege prüfen. Benötigte Felder nicht mit geratenen Werten füllen. IFC-Version nach Empfänger und realem Adapter wählen; IDS kann Informationsanforderungen, BCF Konflikte unterstützen, beide ersetzen keine fachliche Gesamtprüfung.

Native Datei und Austauschdatei wieder öffnen: Geometrie, Öffnungen, Bauteilzuordnung, Eigenschaften und abgeleitete Pläne vergleichen. Mesh oder Rendering nicht als semantisch geprüftes BIM ausgeben. Erst nach realen Tests Unterstützung für konkrete Tools/Versionen behaupten.

## Bild aus Modell

Renderings, Bild-zu-Bild und Materialschnitte stehen in **[Visualisierung](visualisierung.md)**. Für BIM gilt zusätzlich: ein Rendering oder Mesh ist kein semantisch geprüftes Fachmodell, und das Modell bleibt maßgebliche Geometriequelle.
