# Video-Studio

Animierte Videos per Code: Remotion (Schnitt, Text), Three.js (3D im Browser), Manim (Formeln, Kurven),
Blender (3D-Szenen, als Python-Modul `bpy`, ohne Programmoberfläche).

```bash
./setup.sh         # einmalig installieren (Ubuntu/Debian, root)
./render.sh        # Film rendern, nur geänderte Szenen neu
./render.sh --neu  # alles neu, Blender braucht ohne Grafikkarte mehrere Minuten
npm run studio     # Remotion-Vorschau im Browser
```

| Datei | Szene |
| --- | --- |
| `src/Netzqualitaet.tsx` | Hook, Titel und Schnitt (Remotion) |
| `src/Wellen3D.tsx` | Oberschwingungen in 3D (Three.js) |
| `manim/oberschwingungen.py` | Kurve und THD-Formel (Manim) |
| `blender/container.py` | Energie-Container mit Kamerafahrt (Blender) |

Ergebnis: `out/netzqualitaet.mp4`, 1080x1920, 15 s, ohne Ton. Renderergebnisse liegen nicht im Git.

## Lizenz

Remotion ist kostenlos für Einzelpersonen und Firmen mit bis zu 3 Mitarbeitenden. Für grössere Firmen
braucht es eine Company License: https://www.remotion.dev/docs/license/pricing
