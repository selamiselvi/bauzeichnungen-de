# CADCraft-MCP-Adapter

Primäres CAD-Werkzeug dieses Skills. Getestete Ausgangsbasis: CADCraft 0.20.1, stdio-Headless. Andere Versionen und die Brücke zur laufenden App separat prüfen. Fachliche Regeln bleiben übertragbar; keine AutoCAD-Befehle oder BIM-Fähigkeiten unterstellen.

## Sitzung und Fähigkeiten

Vor Mutation aktive Datei/Sitzung und Auftrag bestimmen. Vorhandenen MCP verwenden. Wenn nur die CLI verfügbar ist, installierte ausführbare Datei ermitteln, `mcp --help` lesen und über deren MCP-Transport arbeiten. Kein benutzerspezifischer Pfad im Paket. `mcp --config-dir ''` wurde als isolierte Headless-Sitzung verwendet; `mcp --connect HOST:PORT` bezeichnet dagegen die App-Brücke. Ein Headless-Ergebnis ist nicht automatisch in der App geöffnet.

MCP-Initialisierung, Werkzeugliste, `list_commands` und relevante Befehlsschemas abfragen. CAD mit `tools/call` → `execute` erstellen/ändern; native Lese-/Speicherwerkzeuge verwenden. Rückgabestrukturen beachten: im geprüften Stand `pline` → `handle`, `line` → `handles`, `mview` → `viewports`. Kein Rückgabeschema für alle Befehle annehmen. Fehler/Timeouts nicht als Erfolg werten; nach unklarem Mutationsausgang erst Zustand prüfen, nicht blind wiederholen.

## Geprüfte Rezepte, mit aktueller Schnittstelle abgleichen

| Zweck | Ansatz in 0.20.1 | Ergebnisprüfung |
|---|---|---|
| Modell-mm | `new_drawing(metric=true)`, `setvar INSUNITS=4` | Einheit und Kontrollstrecke nach Wiederöffnung |
| Layerrollen | `layer.new` mit Name, Farbe, `lineweight` in mm; aktuelle Ebene setzen | Entitätseigenschaften und tatsächliche PDF-Breiten |
| Wand/Kontur | geschlossene `pline`, passende Füllung über `hatch` | gültige Kontur, reale Anschlüsse, Öffnungen frei |
| Muster | `hatch` mit Handles/Innenlöchern; `patternText`, `scale`, `angle`, Assoziation | richtige Zeichenform, Inseln und Beschnitt; neutrales PAT ist kein DIN-Material |
| Text | `style` mit verfügbarem Font; `text` | erkannter Font und PDF-Glyphen/Einbettung |
| Bemaßung | `dimstyle`, `dimlinear`; Objektbezug/Assoziation soweit unterstützt | Abstand, Bezugsdaten, Text und PDF unabhängig abgleichen |
| Layout | `layout.new`, `layout.set`, `pagesetup`, `mview`, `viewport.set` | Papier-mm, gesperrter Maßstab/Center, keine doppelte Skalierung |
| Ausgabe | `save`, `open`, `plot` mit `fit=false`, `lineweights=true` | tatsächliche CAD und PDF, nicht bloß `render` |

Modellgeometrie 1:1. Im Papierlayout liegen Beschriftungen direkt in Papier-mm, Layoutplot 1:1; Viewports tragen den Modellmaßstab. Modellplot skaliert modellbasierte Texte/Muster mit: bei neuem Maßstab Annotationsprofil anpassen.

Native Bemaßung bevorzugen. Reale Raumkonturen zur Flächenkontrolle erhalten. Blöcke, Layervererbung, Dateiversionen und DWG-Konverter über tatsächliche Schemas/Fähigkeiten prüfen; deren Vorhandensein folgt nicht aus dieser Rezepttabelle. Zusätzlich **[CAD-Dateistruktur](cad-dateistruktur.md)** anwenden.

## Bekannte Fallen

- Absoluter Fontpfad wurde angenommen, aber als `trueType:false` aufgelöst; `font:"Arial"` funktionierte auf dem Testsystem. Keine universelle Pfadregel daraus ableiten. Angeforderten und tatsächlich exportierten Font unterscheiden, Ersatz bewusst dokumentieren. CAD-Höhe war hier Kapitalhöhe, nicht automatisch PDF-Punktgröße.
- Nach `stretch` waren Maß-Bezugspunkte aktualisiert, `geometry.measurement` zunächst veraltet; nach Speichern/Wiederöffnen stimmte es. Nie allein dem Cache vertrauen, Wiederöffnung nicht als universelle Reparatur behaupten. Kein Textoverride als Workaround für falsche Geometrie.
- Schraffur/Bruchzone tatsächlich beschneiden; überdeckendes Weiß oder Zeichenreihenfolge kann Exportfehler verbergen. Gleiche Kontur für Geometrie, Hatch und Ausschnitt verwenden.
- Geglückter CAD-Befehl kann falsche Symbolform, lose Wandteile oder unplausible Treppe erzeugen. [Fach-/PDF-Prüfung](pruefung.md) ist ein eigener Arbeitsschritt.

## Abgabe und Grenzen

Speichern, erneut öffnen, relevante Entity-Typen/Layer/Maße prüfen, PDF plotten und ansehen. Bei DWG im verlangten Format zurücklesen; DWG-Verluste nicht durch den erfolgreichen DXF-Test kaschieren. Falls ein Format nicht verfügbar ist, verfügbare editierbare Ausgabe und genaue Grenze nennen; keine Dateiendung vortäuschen.

Die R6-Entwicklungstests belegten Papierbreiten 0,13–0,70 mm, neutrales PAT mit Innenloch, Arial/Glyphen, zwei Maßstäbe, Layoutviewports und eine Maßänderung für die getesteten Dateien. Komplette Materialbibliothek, alle DWG-/Fremd-CAD-Fälle und App-Brücke sind dadurch nicht abgenommen. Das beigelegte neutrale Prüfrezept lässt sich getrennt erneut ausführen; bestandene technische Probe ersetzt keine Prüfung des konkreten Bauplans.

## Neutrale technische Probe ausführen

Python 3; für den Prüfer zusätzlich `pdfplumber` und `pypdf`. CLI-Pfad und verfügbaren Font lokal ermitteln. Neues separates Ausgabeverzeichnis wählen, keine Projektdatei verwenden. Die Zeichentreiber verweigern das Überschreiben ihrer früheren DXF-Ausgaben.

```sh
python3 scripts/cadcraft_probe.py --cli /pfad/zur/cadcraft-cli --font Arial --out /tmp/neue-cad-probe
python3 scripts/cadcraft_layout_probe.py --cli /pfad/zur/cadcraft-cli --font Arial --out /tmp/neue-cad-probe
python3 scripts/check_cadcraft_probe.py --out /tmp/neue-cad-probe
```

Anschließend die PDFs rendern und ansehen. Diese Probe prüft abgegrenzte Linien-/Schrift-/Maß-/Hatch-/Layoutfähigkeiten, keine Treppenbemessung, DWG-Kompatibilität oder komplette CAD-Bürostruktur. Eine dieser zusätzlichen Aufgaben benötigt einen eigenen Nachweis.
