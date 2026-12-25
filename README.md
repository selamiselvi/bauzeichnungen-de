# Bauplanstandard DE

**[Skill herunterladen](https://github.com/selamiselvi/bauzeichnungen-de/releases/latest/download/bauzeichnungen-de.zip)** · [Lizenz](LICENSE) · [Quellen](references/quellen.md)

Mit `bauzeichnungen-de` kannst du einem KI-Agenten eine Skizze, einen alten Papierplan oder eine CAD-Datei geben und mit ihm an der Zeichnung weiterarbeiten. Der Skill ist auf deutsche Zeichnungskonventionen ausgerichtet. Er gibt dem Agenten auch vor, wie er das Ergebnis am Original und am exportierten Plan prüfen soll.

## Ausprobieren

> Zeichne diesen Papierplan als bearbeitbare DXF nach. Ich brauche den Grundriss zusätzlich als PDF im Maßstab 1:50. Kennzeichne alle Maße, die du nur aus dem Scan ableiten kannst.

Weitere Beispiele

- „Entwickle zwei Varianten für die Wohnküche. Die tragenden Wände bleiben stehen.“
- „Zeichne den Schnitt durch das Treppenhaus und gleiche die Podeste mit den Fensterhöhen ab.“
- „Erstelle aus diesem Planstand ein einfaches 3D-Modell und zeige mir zwei Perspektiven.“

## Installation

1. Lade unter [Releases](https://github.com/selamiselvi/bauzeichnungen-de/releases) das Paket `bauzeichnungen-de.zip` herunter und entpacke es. Im Ordner `bauzeichnungen-de` liegt die Datei [SKILL.md](SKILL.md) direkt neben den Unterordnern.
2. Lege den **ganzen Ordner** im Skills-Verzeichnis deines Agenten ab. Für [Codex](https://developers.openai.com/codex/skills/) ist das im Benutzerverzeichnis `.agents/skills/bauzeichnungen-de/`. Für andere Agenten mit Unterstützung für [Agent Skills](https://agentskills.io/specification) gilt deren jeweiliger Installationspfad.
3. Öffne eine Arbeitskopie im Agenten und starte zum Beispiel mit „Nutze den Skill bauzeichnungen-de und prüfe, ob du meinen Grundriss öffnen, bearbeiten und als PDF ausgeben kannst.“ Falls der Skill noch fehlt, starte eine neue Sitzung.

Der Skill ist kostenlos. Für das Zeichnen braucht dein Agent Zugriff auf die Projektdateien und ein geeignetes CAD-Werkzeug. Erprobt ist [CADCraft über MCP](references/cadcraft.md). Ein KI-Abo allein richtet diese Verbindung nicht ein. Je nach Aufgabe können weitere Programme oder kostenpflichtige Dienste nötig sein.

## Einsatz im Büro

Ein vorhandener Bürostandard hat Vorrang. Als Ausgangspunkt kannst du das [mitgelieferte Profil](assets/profiles/minimal-de-v1.json) anpassen. Für die Übergabe gibt es eigene Prüfschritte zur [CAD-Dateistruktur](references/cad-dateistruktur.md), zur [Digitalisierung](references/digitalisierung.md) und zur [Ausgabe](references/pruefung.md).

Arbeite mit freigegebenen Kopien. Prüfe vor einer Übermittlung an externe Dienste die Freigabe der Unterlagen. Veröffentliche in Issues keine Kundenpläne, Adressen oder Zugangsdaten.

**Stand 0.3.1 · Pilotversion.** Übertragene Pläne ersetzen kein Aufmaß. Prüfe Maße, Annahmen, Ausführbarkeit und die für dein Projekt geltenden Vorschriften fachlich. Der Skill garantiert weder Normkonformität noch eine Freigabe zur Bauausführung. Der [Visualisierungsablauf](references/visualisierung.md) wurde an einem Projekt erprobt. [BIM](references/bim-visualisierung.md) ist bisher eine methodische Anleitung.

## Paket selbst erstellen

Mit Python ab 3.9 im Repository ausführen. Für die ZIP-Datei einen freien Dateinamen wählen.

```sh
python3 scripts/package_skill.py --output bauzeichnungen-de.zip
```

Der [Paketprüfer](scripts/package_skill.py) prüft lokale Verweise und übernimmt die in [package.json](package.json) aufgeführten Dateien. Die optionalen CAD-Proben sind [hier beschrieben](references/cadcraft.md).

## Lizenz

**Bezahlte Projektarbeit ist erlaubt. Der Skill selbst bleibt kostenlos.**

| Beispiel | Erlaubt? |
|---|---|
| Mit einem eigenen KI-Abo Pläne für Kunden erstellen und abrechnen | Ja |
| Den Skill an den Bürostandard anpassen und die Änderungen intern behalten | Ja |
| Als Büro eine angepasste Version kostenlos auf GitHub teilen | Ja, unter denselben Bedingungen |
| Eine Schulung abrechnen, wenn der Skill unabhängig davon kostenlos zugänglich ist | Ja |
| Eine Kopie oder eine erweiterte Version verkaufen | Nein |
| Den Skill nur zahlenden Abonnenten als Funktion freischalten | Nein |

Bei der Weitergabe des Skills legst du die Lizenz und den Urheberrechtsvermerk bei und kennzeichnest Änderungen. Deine Pläne brauchen keinen Lizenzhinweis. Maßgeblich ist die [Nutzungslizenz für bauzeichnungen-de, Fassung 1.1](LICENSE). Sie ist eine eigene Lizenz mit öffentlich einsehbarem Quelltext (Source Available).
