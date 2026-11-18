# CAD-Dateien für menschliche Weiterbearbeitung

Für jede DWG-/DXF-Erstellung oder -Übergabe anwenden. Eigener anpassbarer Übergabestandard; kein behaupteter universeller DIN-Layerkatalog. Eine gute PDF ersetzt keine verständlich organisierte CAD-Datei.

## Empfängerprofil und Aufbau

Vorhandenen Bürostandard, Zielprogramm und benötigte DWG-/DXF-Version aus Kontext übernehmen. Nur bei entscheidender Unklarheit fragen. Native Datei, Austauschdatei und PDF eindeutig derselben Revision zuordnen. DWG-Unterstützung und benötigte Objektarten tatsächlich prüfen; DXF nicht durch Umbenennen in DWG verwandeln. Erfolgreicher DXF-Test beweist keinen DWG-Roundtrip.

Modell im Maßstab 1:1, definierte Einheit und plausibler Ursprung. Lage-/Höhenbezug und gegebenenfalls Geschossoffsets dokumentieren; reine 2D-Geometrie in vereinbarter Ebene halten, unbeabsichtigte Z-Werte vermeiden. Georeferenzierten Bestand nicht blind zum Ursprung verschieben. Layouts/Ansichtsfenster für Ausgabe statt verzerrter Modellkopien; mehrere Grundrisse mit nachvollziehbarem Geschoss-/Lagebezug.

## Layer und Namen

Benannte Rollen statt Layer 0 für die ganze Zeichnung oder automatisch nummerierter Splitterlayer. Wenige verständliche Gruppen, zusätzliche Unterteilung nur bei Bearbeitungs-/Plotbedarf. Beispiel für einen neuen allgemeinen Bürostandard, nicht DIN-Namen:

| Layer | Inhalt |
|---|---|
| A-WAND-KONTUR / A-WAND-FUELLUNG | Bauteilkonturen und Schnittfüllung getrennt |
| A-FENSTER / A-TUER / A-TUER-BOGEN | Öffnungselemente, bei Bedarf Symbolteile getrennt |
| A-TREPPE / A-TREPPE-ANNO | Stufen/Läufe und Lauflinie/Angaben |
| A-SCHRAFFUR-<MATERIAL> | Nur wo materialbezogene Unterscheidung benötigt wird |
| A-TEXT-RAUM / A-TEXT-HINWEIS | Echte Texte, keine Strichschriftkonturen als Ersatz |
| A-MASS / A-KOTE | Bemaßung und Höhenzeichen |
| A-MOEBEL / A-SANITAER / A-KONTEXT | Unabhängig ausblendbare Ausstattung/Umgebung |
| A-ACHSE / A-SCHNITT / A-RAUMFLAECHE | Bezüge und auswertbare Raumkonturen |
| X-VORLAGE / X-HILFE / P-PLANKOPF | Referenz, Hilfsgeometrie, Papierbeschriftung |

Raum-/Hilfskonturen und Vorlagen nicht plotten, soweit nicht ausdrücklich Teil der Ausgabe. Bestand/Neu/Abbruch als eigene Statusdimension im vereinbarten Schema; nicht gleichzeitig aus Material und Layerfarbe erraten. Relevante Rollen im Layerregister kurz erklären. Styles nachvollziehbar benennen, z. B. `TXT-PLAN-2_5` und `DIM-DETAIL-MM`; Maßstab/Einheit nur benennen, wenn tatsächlich zutreffend.

Linienart/-breite/Farbe möglichst ByLayer, Blockvererbung bewusst nutzen; notwendige Objektüberschreibungen begründen und begrenzen. Layer 0 innerhalb sauber aufgebauter Blöcke kann sinnvoll sein; pauschales Layer-0-Verbot wäre falsch. Keine ganze Zeichnung in einen einzigen unstrukturierten Block packen.

## Bearbeitbare Objekte

- Wände mit nachvollziehbaren verbundenen Konturen; für Flächen/Hatches geschlossene Polylinien oder unterstützte Bauteilobjekte, Löcher erhalten. Eine dokumentierte Linienzeichnung kann passend sein; offene Doppellinien sind nicht in jedem Büro verboten, aber für Flächenauswertung keine geschlossene Wandkontur.
- Wiederkehrende Fenster/Türen/Symbole sinnvoll als benannte Blöcke mit verständlichem Einfügepunkt und Attributen, wenn Host und Empfänger sie erhalten. Keine unnötige Explosion, keine tausend anonymen Fragmente. Bei fehlender Blockfähigkeit konsistent gruppierte/layerbezogene Geometrie und Grenze dokumentieren.
- Texte als TEXT/MTEXT oder gleichwertig; Maße als native Maße, Assoziation wo unterstützt. Manuell aufgebaute Sonderzeichen ausdrücklich behandeln, nicht als assoziativ verkaufen. Erklärte Quelltranskription nach Digitalisierungsvorgaben bleibt Ausnahme für Maßtextüberschreibungen.
- Kreise/Bögen als passende CAD-Objekte, nicht ohne Grund aus sehr vielen Segmenten. Splines/Polylinien abhängig von Empfängerfähigkeit. Schraffuren editierbar und bei Bedarf assoziativ; sichere Begrenzungen und Innenlöcher.
- Fremd-/Proxyobjekte, Xrefs, Raster, Schriften und Plotstile kontrollieren. Erforderliche Abhängigkeiten in portable relative Struktur mit Rechten/Empfängerabgleich liefern; keinen kaputten lokalen Pfad weitergeben.

## Übergabeprüfung aus der exportierten Datei

Wieder öffnen und prüfen: Einheiten, Extents, Layer/Styles/Blöcke, Entity-Typen, Texte, Maßbezüge, Xrefs und Papierbereiche. Null-Längen, unbeabsichtigte Duplikate, weit entfernte Restobjekte, leere Testblöcke und aufgegebene Hilfsdaten bereinigen. Absichtlich deckungsgleiche Kanten, Schraffurgrenzen oder Definitionslayer nicht blind löschen. Audit/Purge nur passend zu tatsächlichem Programm und anschließend erneut prüfen.

**Menschlicher Bearbeitungstest:** In einer Wegwerfkopie Ausstattung ausblenden, eine Tür/deren Block finden und ändern, Raumtext bearbeiten, ein Maß/Bezug nach Geometrieänderung kontrollieren, PDF erneut exportieren. Das muss ohne Entwirren der ganzen Zeichnung möglich sein. Ergebnis und tatsächliches Zielprogramm nennen. Ist nur das Erzeugerprogramm verfügbar, Fremd-CAD-Kompatibilität ausdrücklich ungetestet lassen.

Diese Abnahme zusätzlich zu [Darstellung](darstellung.md) und [fachlicher Prüfung](pruefung.md) führen. Rechtwinkligkeit nur dort erzwingen, wo belegt oder als Normalisierung vereinbart; saubere Dateistruktur rechtfertigt keine Verfälschung des Bestands.
