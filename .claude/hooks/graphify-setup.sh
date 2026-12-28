#!/bin/bash
# Installiert Graphify in Cloud-Sitzungen und baut die Code-Karte (lokal, ohne LLM).
# Fehler blockieren den Sitzungsstart nie.
[ "$CLAUDE_CODE_REMOTE" = "true" ] || exit 0
cd "$CLAUDE_PROJECT_DIR" || exit 0
command -v graphify >/dev/null || uv tool install -q graphifyy==0.9.137 >&2
command -v graphify >/dev/null && graphify extract . --code-only >/dev/null 2>&1
exit 0
