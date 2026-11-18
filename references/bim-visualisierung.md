# BIM und modellgestützte Visualisierung

Methodischer Rahmen; im ersten Skill keine durchgeprüfte BIM-Integration. Werkzeuge zur Laufzeit entdecken, keine BIM-Fähigkeit aus allgemeinen CAD-3D-Befehlen ableiten. Quellen Q42–Q49 und Q57/Q58 in [Quellen](quellen.md).

## BIM

Volumenmodell, semantisches Fachmodell und vereinbarte BIM-Lieferung unterscheiden. Zweck/AIA, Informationsbedarf (Geometrie, alphanumerische Angaben, Dokumentation), BAP/Verantwortung und Empfänger festlegen. Nicht jede Schraube modellieren; passende 2D-Details dürfen ergänzen, müssen zum Modellstand passen.

Einheiten, Ursprung, Lage-/Höhenbezug, Transformation, Geschosse/Räume, Objekt-IDs, Klassifikation und Material-/Eigenschaftsbelege prüfen. Benötigte Felder nicht mit geratenen Werten füllen. IFC-Version nach Empfänger und realem Adapter wählen; IDS kann Informationsanforderungen, BCF Konflikte unterstützen, beide ersetzen keine fachliche Gesamtprüfung.

Native Datei und Austauschdatei wieder öffnen: Geometrie, Öffnungen, Bauteilzuordnung, Eigenschaften und abgeleitete Pläne vergleichen. Mesh oder Rendering nicht als semantisch geprüftes BIM ausgeben. Erst nach realen Tests Unterstützung für konkrete Tools/Versionen behaupten.

## Bild aus Modell

Modellrevision, Kamera, Perspektive und Ausschnitt fixieren. Rohansicht als Bild-zu-Bild-Eingang, Stil-/Materialreferenzen getrennt verwenden. Aus Text neu erfundenes Gebäude ersetzt keine projekttreue Visualisierung.

Invarianten vor Auftrag: Silhouette, Geschosse, Öffnungsanzahl/-lage, Brüstung/Sturz, Dachrand, Geländeanschluss und Kamera. Material, Licht, Atmosphäre als erlaubte Änderungen. Nach Generierung gegen dieselbe Modellansicht vergleichen; schöne Bilder mit verschobenen Fenstern sind Abweichungen. Unsichtbare Konstruktion lässt sich daraus nicht prüfen. Modell bleibt maßgebliche Geometriequelle.

Vorhandenes geeignetes Bildwerkzeug/Skill nutzen. Bei anderem Agenten tatsächliche Bild-zu-Bild-Fähigkeit, Schema, Bildrollen, Authentifizierung und Ausgabewege prüfen; keine erfundenen Providerparameter. Fehlt die Anbindung, konkret sagen welche Fähigkeit fehlt und Einrichtung anhand aktueller Anbieteranleitung erklären; keine Schlüssel im Chat anfordern. Bestehende Auftrags-ID vor Wiederholung prüfen.

Gezielt korrigieren; bei wiederholtem Geometrieverlust enger bearbeiten oder modellbasiert rendern, statt endlos neue Varianten zu generieren. Ergebnis im Projekt mit Modell-/Kamerabezug speichern; App-Cache ist keine alleinige Projektablage. Keine unnötigen Duplikate pro Veröffentlichungskanal. Generierte Bilder sind keine metrischen Nachweise.
