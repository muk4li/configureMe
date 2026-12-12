#!/usr/bin/bash
set -euo pipefail
# Authenticate archive externally BEFORE extracting or executing any file.
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
export PYTHONDONTWRITEBYTECODE=1
/usr/bin/python3 -B verify_manifest.py
if [[ $# -eq 0 ]] || [[ $# -eq 1 && "$1" == "--apply" ]]; then
  exec /usr/bin/python3 -B local_setup.py --plan plan.json "$@"
fi
exec /usr/bin/python3 -B local_setup.py "$@"
