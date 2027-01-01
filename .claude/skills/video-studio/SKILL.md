---
name: video-studio
description: Baut animierte Videos per Code mit Remotion, Three.js, Manim und Blender im Ordner video-studio. Aktivieren, wenn Burak ein animiertes Video, Reel, TikTok, Short, Erklärvideo, eine 3D-Animation, animierte Diagramme, Kurven oder Formeln will, oder Remotion, Three.js, Manim oder Blender nennt. Nicht für KI-generierte Videoclips (Kling, Veo).
---

# Video-Studio

Arbeitsordner: `video-studio/`. Fehlt dort `.venv` oder `node_modules`: zuerst `./setup.sh`.

## Welches Tool wofür

- **Remotion** (`src/`): Hook, Titel, Untertitel, Schnitt. Immer die letzte Stufe, setzt alles zusammen.
- **Three.js** (`src/*3D.tsx`, über `ThreeCanvas`): einfache 3D-Objekte, Datenwellen.
- **Manim** (`manim/`): Formeln, Kurven, Diagramme.
- **Blender** (`blender/`, Modul `bpy`): realistische 3D-Szenen mit Licht und Material.

Nur nehmen, was die Szene braucht. Vorhandene Szenen als Vorlage verwenden.

## Ablauf

1. Hook und Szenenfolge in Stichworten festlegen. Fehlt ein echtes Erlebnis oder ein Messwert: fragen, nie erfinden.
2. Je Szene zuerst ein Standbild rendern und ansehen, erst dann das Video:
   - Blender: `.venv/bin/python blender/container.py build/still 105 50`
   - Manim: `.venv/bin/manim render -s --media_dir build/manim manim/oberschwingungen.py Oberschwingungen`
   - Remotion: `npx remotion still src/index.ts Netzqualitaet out/still.png --frame=60`
3. `./render.sh`, danach Einzelbilder aus dem fertigen MP4 kontrollieren.

## Stolpersteine

- In Remotion jede Bewegung aus `useCurrentFrame()` ableiten, keine CSS-Animationen und kein `useFrame`.
- Blender rechnet ohne Grafikkarte, rund 4 s pro Bild bei 720x1280 in der Cloud. Im Hintergrund starten.
- Szenenlänge in Manim und Blender muss zur Dauer in `src/Netzqualitaet.tsx` passen (30 Bilder/s).
- 9:16: oben und unten sowie rechts Platz für die Bedienelemente von TikTok lassen.
- Rechenmodelle im Bild als Modell kennzeichnen.
- Remotion ist nur für Einzelpersonen und Firmen bis 3 Mitarbeitende gratis. Für NEXA als Einzelperson in
  Ordnung, für Videos im Auftrag von Mobil in Time vorher auf die Company License hinweisen.
