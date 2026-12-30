#!/usr/bin/env bash
# macOS double-clickable launcher (GUI)
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
if command -v python3 >/dev/null 2>&1; then
  exec python3 "$ROOT/src/dsc_yt_t_gui.py" "$@"
fi
osascript -e 'display alert "Python 3 not found" message "Install Python 3 from python.org or Homebrew, then run again."'
exit 1
