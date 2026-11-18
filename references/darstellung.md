# Darstellung und Büroprofil

Für jede technische Zeichnung laden. Profilparameter sind eigene Gestaltungsvorgaben, keine universellen DIN-Pflichten. Quellen-IDs in [Quellen](quellen.md); operative Ausgabeprüfung in [Prüfung](pruefung.md).

## Profil wählen

Bestehenden Büro-/Empfängerstandard zuerst übernehmen. Sonst [minimal-de-v1.json](../assets/profiles/minimal-de-v1.json) als anpassbares Startprofil verwenden. Es bündelt im Entwicklungstest verwendete Werte, ist als gesamtes Profil noch nicht unabhängig abgenommen. Geltung: reduzierte Entwurfsdarstellung, insbesondere Grundriss 1:50; Detail-/Behördenanforderungen gesondert behandeln. Änderungen mit Version und Grund speichern, nicht von Blatt zu Blatt improvisieren.

Priorität: einschlägige auftrags-/empfängerbezogene Anforderungen → vereinbartes Büro-/Projektprofil → begründete Annahme. Norm, Gesetz, Vertrag und Stil unterscheiden; Konflikte gezielt klären. Eine Nutzerpräferenz wird nicht zur deutschen Norm.

## Linien, Farbe, Material

Material, Bauzustand, grafische Rolle und Bearbeitungsfarbe separat führen. Schnitt, Ansicht, verdeckt, Achse, Maß, Hinweis, Schraffur und Kontext brauchen unterscheidbare Rollen.

Default des Minimalprofils: geschnittene Wände im Entwurfsgrundriss 1:50 materialunabhängig schwarz, keine grauen Schichtstreifen. Sichtkanten 0,25 mm, untergeordnete Kanten 0,18 mm, Maß/Hinweis/Schraffur 0,13 mm; Schnittkontur 0,50 mm. Das sind Büroparameter. Türblatt 0,13 mm/#555555, Schwenkbogen 0,09 mm/#999999 als zurückhaltende Variante; bei schlechtem Ausdruck verstärken. Anschlag und Öffnungsfunktion bleiben lesbar. Kein pauschales Entfernen der Türbögen. Bestehende Quellsymbolik bei Digitalisierung bewusst behandeln.

Q81 belegt abgedruckte Breitenfamilien, z. B. 0,18/0,35/0,70 mm; daraus folgt keine feste Maßstabzuordnung. Das Minimalprofil ist keine unverändert übernommene Norm-Liniengruppe. Bei verlangter Normgruppe diese konkret auswählen und vollständig zuordnen.

Rot nicht automatisch für Neubau verwenden. Bauzustandsfarben/-schraffuren richten sich bei Bauvorlagen nach aktuellem Landes-/Empfängerprofil. Revision und Material sind andere Bedeutungen; Legende und Schwarzweißlesbarkeit passend prüfen. Eigene Arbeitslayerfarben müssen nicht mit Plotfarben identisch sein.

Materialzeichen aus tatsächlich geprüfter Referenzabbildung oder explizit benannter Konvention übernehmen. Musternamen wie AR-CONC beweisen keine Normzuordnung. Historische Lehrtafel Q80 unterscheidet Beton und Stahlbeton; Q81 enthält ausgewählte aktuelle-2024-Materialauszüge. Keine komplette heutige Materialbibliothek behaupten. Bei anderer Fassung oder unbekanntem Werkstoff gezielt nachschlagen.

Dämmzeichen: Materialbezeichnung, Form und Schichtrichtung festlegen. Die im Test bestätigte weiche Darstellung nutzt runde S-Schlaufen, keine gekreuzten Sinuslinien oder Trapeze. Musterbreite an Schicht anpassen; Randberührung als Büroentscheidung, nicht pauschale DIN-Pflicht. Starre/kompressible Ausführung nicht allein aus einem beliebigen Zickzack ableiten. Begrenzung, Inseln, vollständige Abdeckung und Papierdichte prüfen. Dünne Schichten nötigenfalls vereinfacht mit Verweis darstellen, reale Geometrie nicht aufblasen.

## Maße, Höhen und Beschriftung

Erforderliche Maße nach Zweck, Quelle und Bezug wählen. Außenketten nachvollziehbar von Einzel-/Öffnungsbezügen über Teilbezüge zu Gesamtmaßen ordnen, keine Pflicht zu genau drei Ketten. Kleinere Maße näher am Objekt; unnötige Doppelbemaßung vermeiden. Roh-/Fertig-/Achsbezug und Einheit angeben. Bei Digitalisierung [Quellmaße](digitalisierung.md) erfassen.

Q85: Maßhilfs-/Hinweislinien als schmale Volllinien; Maßtexte grundsätzlich parallel oberhalb der Maßlinie, möglichst mittig, mit Abstand; gelesener Mindestabstand zwei Linienbreiten, Hilfslinienüberstand ungefähr acht Linienbreiten. Gleichartige Maßbegrenzung konsistent verwenden. Gebäudespezifische Sonderfälle separat prüfen. Die Minimalprofil-Abstände sind großzügigere eigene Layoutwerte, keine neuen DIN-Angaben.

Normale CAD-Maße aus tatsächlicher Geometrie; kein verdeckter Textoverride zur Reparatur falscher Maße. Modellpräzision, Messunsicherheit und Anzeigeformat trennen. Einheitenprofil festlegen, im Zweifel einheitliche m oder mm statt ungeprüfter gemischter m/cm-Konvention. Maßtexte dürfen weder durch Hilfslinien noch durch Geometrie laufen.

Höhenkote: Nullpunkt, betroffene Fläche, Roh/Fertig und OK/UK bestimmen. Symbolspitze liegt auf der Bezugsfläche. Büroprofil der getesteten Schnitte: Rohkoten gefüllt, Fertigkoten offen; OK-/UK-Text so setzen, dass Bauteil und Hinweis nicht kollidieren. Nicht als vollständig verifizierten universellen Zeichensatz ausgeben. „UKRD +2,76“ ist eine Höhenlage, nicht automatisch eine lichte Raumhöhe; letztere zwischen tatsächlichen Fertigoberflächen bemaßen. BRH-Bezug ausdrücklich festlegen.

Hinweislinien zum richtigen Bauteil führen, Endpunkt und Text eindeutig; Durchkreuzen anderer Texte vermeiden. Ein durchgehender Leader ist nicht per se falsch. Textfreiraum im Papiermaß, nicht nur Bildschirmzoom beurteilen.

## Blatt, Maßstab und reduzierte Gestaltung

Modell in realer definierter Einheit 1:1. Papierlänge = Modelllänge / Maßstabsnenner bei gleichen Einheiten. Modellbasierte 2,5-mm-Papierschrift braucht bei 1:50 nominal 125 mm Modellhöhe; tatsächliche Font-Kapitalhöhe prüfen. Layouttexte direkt im Papiermaß. Ein Millimeter Bauteildicke ergibt bei 1:50 nur 0,02 mm auf Papier: Lesbarkeit verlangt Vereinfachung oder separates Detail, nicht falsche Bauteildicke.

Zeichnung erhält Hauptfläche. Kompakter Plankopf, keine dekorative obere Linie oder große Erklärungsspalte. Identifikation, Planinhalt/Geschoss, Datum/Revision/Status, Blatt, Maßstab je Ansicht, Einheiten/Bezug und nötige Autor-/Empfängerfelder erhalten. Nordpfeil nur mit bekannter oder ausdrücklich angenommener Orientierung; Schnitte eindeutig referenzieren. Empfängerpflichtfelder nicht aus Stilgründen weglassen. Keine universelle 170/180/185-mm-Plankopfbreite behaupten (Q87/Q88).

Schrift 2,5 mm als Startwert für Maße/kleine Texte, Raumtext 3,5 mm; Fontverfügbarkeit und PDF prüfen. Keine fremden Fonts mitverteilen. Blattformat passend zur Zeichnung wählen; Formatwechsel darf den Maßstab nicht heimlich ändern. Keine automatische Einpassung bei zugesagtem Maßstab.

Verkürzungsdarstellung: Modell ungekürzt halten, getrennte Ausschnitte/Bruchdarstellung mit echten Maßwerten. Hatch und Bruchgrenze identisch beschneiden; keine stehen gebliebenen Randstriche oder abgeschnittenen Nachbarbauteile. Höhe/Geometrie niemals aus dem verkürzten Papierbild messen.
