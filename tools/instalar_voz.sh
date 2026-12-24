#!/bin/bash
# Prepara la voz de Lucía en un entorno aparte (~/.voz-g24) y descarga los modelos. Se puede repetir sin problema.
# Red necesaria: pypi.org, huggingface.co y us.aws.cdn.hf.co.
set -euo pipefail
V="$HOME/.voz-g24"
[ -x "$V/bin/python" ] || python3 -m venv "$V"
"$V/bin/pip" install -q --disable-pip-version-check --no-cache-dir qwen-tts faster-whisper soundfile
HF_HUB_DISABLE_XET=1 "$V/bin/python" - <<'PY'
from huggingface_hub import snapshot_download
for repo in ("Qwen/Qwen3-TTS-12Hz-0.6B-Base", "Systran/faster-whisper-small"):
    print(repo, snapshot_download(repo))
PY
echo "VOZ LISTA"
