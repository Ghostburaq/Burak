#!/usr/bin/env bash
# Rendert die Szenen und schneidet sie zu out/netzqualitaet.mp4 zusammen.
# Manim und Blender laufen nur neu, wenn ihr Skript geaendert wurde. Alles neu: ./render.sh --neu
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build public out
if [ "${1:-}" = "--neu" ]; then rm -f public/manim.mp4 public/blender.mp4; fi

if [ manim/oberschwingungen.py -nt public/manim.mp4 ]; then
  rm -rf build/manim
  .venv/bin/manim render --media_dir build/manim -o manim.mp4 manim/oberschwingungen.py Oberschwingungen > build/manim.log 2>&1 \
    || { cat build/manim.log; exit 1; }
  find build/manim -name manim.mp4 -exec cp {} public/manim.mp4 \;
fi

if [ blender/container.py -nt public/blender.mp4 ]; then
  rm -rf build/blender
  .venv/bin/python blender/container.py build/blender 105 > build/blender.log 2>&1 || { tail -30 build/blender.log; exit 1; }
  ffmpeg -v error -y -framerate 30 -i build/blender/f_%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p public/blender.mp4
fi

npx remotion render src/index.ts Netzqualitaet out/netzqualitaet.mp4
