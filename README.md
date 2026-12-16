# Bauplanstandard DE

Portabler Architektur-Skill **`bauzeichnungen-de`**, Version **0.2.0**. Kurzer Einstieg mit bedarfsabhängigen Referenzen für Planung, Digitalisierung, Darstellung, CAD-Weiterbearbeitung, Ausgabeprüfung und Visualisierung. CADCraft-MCP ist der erste getestete Adapter. Neu in 0.2.0: der Weg vom Planstand zum Bild (Blender-Grundmodell, Bild-zu-Bild, Materialschnitt), an einem Projekt erprobt. BIM bleibt ein methodisches Modul ohne abgenommene Integration.

## Verwenden

[`SKILL.md`](SKILL.md) ist der Einstieg. In einem unterstützenden Agenten beispielsweise: „Nutze $bauzeichnungen-de, um diesen Grundriss zu digitalisieren.“ Ein vorhandenes Büroprofil hat Vorrang; das mitgelieferte Minimalprofil ist anpassbar.

Für Codex den Paketordner unter dem Namen `bauzeichnungen-de` im lokalen Skills-Verzeichnis installieren; nach einer neuen Installation gegebenenfalls eine neue Sitzung starten. Andere Agenten benötigen Unterstützung für das Agent-Skills-Format und passende CAD-/Dateiwerkzeuge. Absolute Installationspfade, Schlüssel und Kundendaten gehören nicht ins Paket.

## Paket und Entwicklung

`package.json` legt die Laufzeitdateien explizit fest. `scripts/package_skill.py --output /pfad/bauzeichnungen-de.zip` prüft lokale Verweise und erstellt ein portables Archiv. Forschung, Verdichtung und private Testzeichnungen werden nicht mitgepackt. Die Quellarbeit bleibt lokal erhalten; [`references/quellen.md`](references/quellen.md) enthält ausgewählte Fundstellen und Zugriffsgrenzen.

Eigene technische CADCraft-Proben sind in [`references/cadcraft.md`](references/cadcraft.md) beschrieben. Sie beweisen weder vollständige Normkonformität noch bauliche Ausführungsreife. Die nächste fachliche Erprobung erfolgt an realistischen Aufgaben und Änderungen, einschließlich menschlicher Beurteilung.

Diese erste Version ist ein Pilot. Historische Normstatusangaben sind bei konkreter Anwendung zu prüfen; vollständige Material-/Sonderzeichenbibliotheken und fremde CAD-Programme sind nicht pauschal abgenommen. Das Paket enthält keine fremden Normvolltexte, Planvorlagen oder Schriftdateien.
