#!/usr/bin/env bash
# Installiert Remotion, Three.js, Manim und Blender (als Python-Modul bpy). Ubuntu/Debian, root.
set -euo pipefail
cd "$(dirname "$0")"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq --no-install-recommends \
  ffmpeg libpango1.0-dev libcairo2-dev pkg-config build-essential \
  texlive-latex-extra texlive-fonts-recommended cm-super-minimal dvisvgm fonts-inter \
  libxkbcommon0 libsm6 libxi6 libxxf86vm1 libxfixes3 libgl1 libegl1 > /dev/null
uv venv --quiet --allow-existing --python 3.13 .venv
uv pip install --quiet -p .venv -r requirements.txt
npm ci --no-fund --no-audit
.venv/bin/python -c "import bpy, manim; print('Blender', bpy.app.version_string, '| Manim', manim.__version__)"
