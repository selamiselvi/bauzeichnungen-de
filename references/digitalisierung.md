# Digitalisierung und Quelltreue

Eigene Prozessregeln aus praktischen Übertragungsfehlern; Bundesbau-/Bestandsmethodik Q94/Q95 ist ergänzender Kontext, keine pauschale Privatkundenpflicht. [Quellen](quellen.md), [Darstellung](darstellung.md), [Prüfung](pruefung.md).

## Auftrag und Eingang

Unterscheide originalgetreue Übertragung, grafische Normalisierung und planerische Überarbeitung. Bei Normalisierung schiefe Papierlinien nicht automatisch als schiefe Bestandswand übernehmen; umgekehrt echte Bestandsabweichungen nicht still rechtwinklig machen. Geometrische Interpretation dokumentieren, keine ungefragte Neuplanung.

Original unverändert erhalten. Quelle/Revision, Raster/Vektor, Ausschnitt, Verzerrung, Einheiten, Bezugsmaße und unlesbare Stellen erfassen. CAD zusätzlich auf Fremd-/Proxyobjekte, Referenzen, Schriften und Maßtextüberschreibungen prüfen. Vorhandene Bemaßung gehört in die Eingangsprüfung, nicht erst in eine spätere Verschönerung.

Kalibrierung L/p mit gesicherter Strecke; unabhängige Kontrollstrecken in beiden Richtungen verwenden. DPI oder Papiergröße beweisen bei einem veränderten Scan keinen Maßstab. Lokale Papierverformung wird nicht durch einen einzigen Faktor behoben. Präzision im CAD ist keine Präzision des Bestands.

## Übertragen

Register für Wände/Knoten, Öffnungen, Treppen, Texte, Maße und Symbole führen. Quelle, Interpretation und neu ergänzte schematische Zeichen unterscheidbar halten. Für kleine Pläne jede Öffnung mit ID erfassen. Bei unklarem Material kein vermeintlich normatives Materialmuster erfinden.

Für jede Quellbemaßung getrennt prüfen: Zahl lesbar? Einheit bekannt? Endpunkte sicher? Roh-/Fertigbezug bekannt? Nicht Öffnungshöhe/BRH als horizontales Teilmaß lesen. Lesbares übernehmen, unsichere Lesarten markieren, fehlende Werte gezielt offenhalten. Einzelunsicherheit rechtfertigt nicht das Weglassen aller Maßketten. Bei ungeklärten Endpunkten keine erfundene Maßlinie setzen; Befund neben der Zeichnung lokalisieren.

Quellwert, gemessene Modelllänge und Aufmaß getrennt halten. Maßketten gegen Gesamtabmessung und andere Richtungen prüfen. Bei Widerspruch keinen Maßtext heimlich überschreiben oder Geometrie passend rechnen. Nur bei ausdrücklich gekennzeichneter Quelltranskription sind bewusste CAD-Textüberschreibungen vertretbar: Herkunft/Bezug registrieren, Anzeige gegenüber tatsächlicher Modelllänge prüfen und automatische Aktualisierung nicht behaupten. Q/?/offen kann eine erklärte Arbeitskonvention sein, ist kein DIN-Zeichensatz. Vollständig unlesbare Ketten nicht als fertige Bemaßung zählen.

## Gezielt vergleichen

Original und exportierte Zeichnung in gleicher Orientierung/vergleichbarem Ausschnitt nebeneinander oder überlagert prüfen:

- Wandknoten: Anschlussflächen, reale Verbindung, Reststücke; ein geschlossenes Polygon kann trotzdem isoliert sein. Lücken nicht durch dicke Linien verstecken.
- Fenster: beide Laibungen, Rahmen-/Glasenden, Fensterbank, Innen-/Außenrichtung. Jede Linie braucht eine Rolle; schematische Zeichen müssen zusammenhängend und lesbar sein. Absichtlich getrennte Bauteile nicht allein wegen eines Konnektivitätstests verbinden.
- Türen: Öffnung/Anschlag, Nachbarwände und Bogen; kopierte Ausschnitte dürfen keine lose Ecke erzeugen.
- Treppen: **[Treppenreferenz](treppen.md) laden**, jede erkennbare Stufe und Überlagerung vergleichen. Ein ähnlicher Stufenfächer ist keine quellgetreue Übertragung.
- Bemaßung/Texte: vollständige Übernahme der vereinbarten Inhalte, richtige Referenzen und lesbare Platzierung; keine OCR-Zahl ungeprüft übernehmen.

Nach gemeinsamem Symbolfix alle Instanzen/Orientierungen erneut prüfen. Gegenprobe mit dem zuvor falschen Export durchführen, wenn vorhanden. Den Befund konkret dokumentieren; „Scan unscharf“ entschuldigt keine Abweichung in klar erkennbaren Teilen.

Zusätzlich die [CAD-Dateistruktur](cad-dateistruktur.md) anwenden: benannte Layer, geeignete Objekttypen, sinnvolle Blöcke und echte Bearbeitungsprobe.

Liefern: editierbare CAD-Geometrie, geforderte Blattanordnung/PDF, Quell-/Maßstatus und kritische Restfragen. Kein Rasterbild als CAD-Ersatz. Ohne verlässliche Maßbasis keine maßhaltige Bestandsfreigabe; bekannte Übertragungsfehler vor einer Fertigmeldung beheben.
