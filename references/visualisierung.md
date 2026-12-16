# Visualisierung aus dem Planstand

Für Renderings, Schaubilder und Materialschnitte. Eigener Arbeitsweg aus einem durchgeführten Projekt (Blender 5.2 und Bild-zu-Bild, 22.11.2026); kein Normthema. Werkzeug-, Modell- und Anbieternamen veralten schnell: vor Verwendung den tatsächlichen Stand prüfen, nichts aus dieser Datei als heute gültig voraussetzen.

## Grundsatz

Architektur braucht Maßtreue. Die Geometrie kommt aus einem Modell, das aus demselben Gebäudestand entsteht wie die Pläne. Eine Bild-KI verfeinert nur Oberfläche, Licht und Umgebung. Ein rein aus Text erzeugtes Bild zeigt ein anderes Gebäude und ist keine Visualisierung des Projekts.

## Weg wählen

1. **Ansage des Nutzers geht vor.** Nennt er ein Programm (Lumion, Twinmotion, Enscape, D5, eigenes Blender-Setup, ein bestimmtes Bildmodell), dieses verwenden. Lässt es sich nur über die Oberfläche bedienen, vorhandene Computersteuerung nutzen; fehlt sie, das konkret sagen und den nächsten gangbaren Weg anbieten.
2. **Ohne Ansage: Blender als Grundmodell.** Blender ist kostenlos und skriptbar. Installation prüfen; fehlt es, Installation aus der offiziellen Quelle vorschlagen und vor dem Herunterladen zustimmen lassen.
3. **Danach die Vollendung nach Umgebung wählen:**
   - *Bildwerkzeug mit Bildeingang vorhanden* (manche Agentenumgebungen bringen eine eigene Bildgenerierung mit, etwa Codex oder Antigravity; zur Laufzeit feststellen, nicht annehmen): Rohrendering als Bild-zu-Bild-Eingang verwenden. Kein Schlüssel nötig.
   - *Kein Bildwerkzeug* (zum Beispiel Claude Code ohne Zusatz): dem Nutzer einmal in einfachen Worten zwei Wege anbieten und entscheiden lassen. (a) Vollständig in Blender weiterarbeiten: kostenlos, bleibt exakt, wirkt ohne Material- und Umgebungsbibliothek weniger fotorealistisch. (b) Externe Bild-KI über einen API-Zugang, etwa fal.ai: fotorealistisch, kostet pro Bild einen kleinen Betrag, braucht einen Schlüssel.
   - Ist bereits ein Schlüssel als Umgebungsvariable gesetzt, darf er nach Zustimmung des Nutzers verwendet werden. Keine Schlüssel im Chat anfordern oder anzeigen; Einrichtung anhand der aktuellen Anbieteranleitung erklären.

Technisch unerfahrene Nutzer nicht mit Werkzeugfragen allein lassen: den Standardweg vorschlagen, Kosten und Aufwand nennen, eine Entscheidung erbitten.

## Grundmodell in Blender

- Per Skript im Hintergrundmodus aufbauen (`Blender --background --python …`), aus denselben Zahlen wie die Pläne; keine zweite, abgetippte Geometrie. Skript und `.blend` beim Projekt ablegen.
- Einheit Meter, Ursprung und Achsen wie im Plan. Bauteile einzeln und sprechend benennen (Wand, Balken, Stütze, Glas), damit der Nutzer in Blender weiterarbeiten kann.
- Genauigkeit vor Ausstattung: Baukörper, Öffnungen, Dach, Tragwerk, Glasflächen vollständig; Möbel und Umgebung nur als einfache Körper an der richtigen Stelle.
- Materialien grob, aber unterscheidbar (Beton, Holz, Stahl, Glas, Boden, Gelände). Wiederkehrende Fugen- oder Rasterbilder als einfache Textur andeuten: sie geben der Bild-KI Halt.
- Kameras benennen und mit Standpunkt, Ziel und Brennweite im Skript festhalten. Soll ein Foto nachgestellt werden, Standpunkt daraus ableiten und Abweichungen (etwa seitenverkehrter Grundriss) benennen.
- Erst klein und schnell rendern und ansehen, dann die Endauflösung. Belichtung je Kamera einstellen: Außenbilder überstrahlen leicht, Innenbilder werden zu dunkel.
- Modell gegen den Plan prüfen: Außenmaße, Höhen, Anzahl wiederkehrender Bauteile, Lage der Öffnungen.

In Blender 5.2 erprobt, in anderen Versionen prüfen: Glas über `Transmission Weight` am Principled BSDF; Himmelstextur mit versionsabhängigem Typnamen (vorhandene Werte abfragen statt festen Namen setzen); Cycles mit GPU, wo verfügbar.

## Bild-zu-Bild

Eingang ist das eigene Rohrendering. Stil- oder Materialreferenzen als getrennte Bilder mit klarer Rolle mitgeben, nicht mit der Geometrievorlage vermischen. Fotos Dritter nur hochladen, wenn der Nutzer das ausdrücklich will.

Prompt in dieser Reihenfolge aufbauen:
1. **Unveränderliches:** Kamera, Perspektive, Bildausschnitt, Baukörper und Proportionen; kein Bauteil hinzufügen, entfernen, verschieben oder umformen; Anzahl und Abstand wiederkehrender Elemente erhalten.
2. **Erlaubtes:** Materialien mit konkreter Beschreibung je Bauteil, Licht, Spiegelungen, Umgebung.
3. **Szene je Bild:** was die einfachen Körper bedeuten (dieser Block ist eine Gabionenwand, dieser Kegel ein Nadelbaum), Wetter, Tageszeit, Ort.
4. **Leben, zurückhaltend:** wenige Gegenstände; Personen nur auf Wunsch, dann am besten mit Bewegungsunschärfe wie bei einer Langzeitbelichtung.

Für eine Bildserie dieselbe Umgebung in jedem Prompt beschreiben; sonst erfindet das Modell je Bild einen anderen Ort. Nachträgliche Ergänzungen (etwa Personen) auf dem bereits verfeinerten Bild ausführen und ausdrücklich verlangen, dass alles andere unverändert bleibt.

Ergebnis neben das Rohrendering legen und vergleichen: Silhouette, Dachrand, Öffnungen, Stützen und Träger, Anzahl wiederkehrender Elemente, Einrichtung. Erfundenes (zusätzliche Leuchte, andere Stühle, anderer Hintergrund) als Abweichung benennen. Gezielt nachbessern; bei wiederholtem Geometrieverlust enger formulieren oder im Modell lösen, statt endlos Varianten zu erzeugen. Vor einer Wiederholung prüfen, ob ein laufender Auftrag bereits ein Ergebnis hat.

## Materialschnitt aus einer Detailzeichnung

Eine Schnittzeichnung lässt sich als flaches Bild „wie aufgesägt und fotografiert“ ausgeben. Zeichnungsbereich ohne Plankopf ausschneiden und als Eingang verwenden. Im Prompt: strikt orthogonal, ohne Perspektive; jede Kontur und Dicke erhalten; je Schraffurfläche das echte Material nennen; alle Texte, Maße, Führungslinien, Koten und Schraffurlinien entfernen; ausdrücklich verbieten, Zeichensymbole im Material wiederzugeben (sonst bleibt etwa das Dämmsymbol als Linie in der Wolle stehen).

Das Ergebnis ist eine Illustration. Dünne Schichten (Folien, Randverbund) gehen leicht verloren, Untergründe werden frei ergänzt. Maßgeblich bleibt die Zeichnung.

## Vollständig in Blender

Wenn keine Bild-KI gewünscht oder möglich ist: Materialien mit Texturen, Himmels- oder HDRI-Licht, Bepflanzung und Ausstattung aus frei nutzbaren Bibliotheken. Lizenzen der Assets beachten und beim Projekt vermerken. Aufwand und erreichbare Bildwirkung dem Nutzer vorher ehrlich nennen.

## Erprobter Anbieterweg (Stand 22.11.2026)

fal.ai über die Warteschlangen-Schnittstelle, Schlüssel aus der Umgebungsvariable `FAL_KEY`. Verwendet wurde ein Bearbeitungsmodell der GPT-Image-Reihe mit einem Bild als Eingang, fester Ausgabegröße und hoher Qualität; Laufzeit rund 40 Sekunden je Bild. Vor jedem Einsatz Modellkennung und Eingabeschema aus dem öffentlichen Modellverzeichnis und der Schnittstellenbeschreibung des Anbieters lesen; keine Parameter aus dem Gedächtnis. Abrechnung nach Verbrauch: dem Nutzer vorab eine Größenordnung nennen und sagen, wenn der genaue Betrag nicht auslesbar ist.

## Ablage und Kennzeichnung

Rohrenderings, verfeinerte Bilder, Skripte und die vollständigen Prompts mit Modell und Datum beim Projekt speichern, getrennt nach Modell und Visualisierung; der App-Cache ist keine Projektablage, und es braucht keine Kopien je Veröffentlichungskanal. Bekannte Abweichungen zum Modell dort notieren. KI-erzeugte Bilder als solche kennzeichnen; bei Nachbauten das Vorbild und dessen Urheber nennen. Generierte Bilder sind keine maßlichen oder konstruktiven Nachweise.
