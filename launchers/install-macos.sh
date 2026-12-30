#!/usr/bin/env bash
set -euo pipefail
echo "==> Installing dsc_yt_t (macOS)"
if ! command -v python3 >/dev/null 2>&1; then
  if command -v brew >/dev/null 2>&1; then
    brew install python
  else
    echo "Python 3 not found. Install Homebrew (https://brew.sh) or Python from python.org." >&2
    exit 1
  fi
fi
if ! command -v ffmpeg >/dev/null 2>&1; then
  if command -v brew >/dev/null 2>&1; then
    brew install ffmpeg
  else
    echo "ffmpeg not found. Install it with: brew install ffmpeg"
  fi
fi
python3 -m pip install --user --upgrade yt-dlp

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
INSTALL_DIR="$HOME/.local/share/dsc_yt_t"
mkdir -p "$INSTALL_DIR" "$HOME/.local/bin"
cp -r "$ROOT/src" "$ROOT/launchers" "$ROOT/requirements.txt" "$INSTALL_DIR/"

cat > "$HOME/.local/bin/dsc-yt-t" << EOF
#!/usr/bin/env bash
exec python3 "$INSTALL_DIR/src/dsc_yt_t.py" "\$@"
EOF
cat > "$HOME/.local/bin/dsc-yt-t-gui" << EOF
#!/usr/bin/env bash
exec python3 "$INSTALL_DIR/src/dsc_yt_t_gui.py" "\$@"
EOF
chmod +x "$HOME/.local/bin/dsc-yt-t" "$HOME/.local/bin/dsc-yt-t-gui"
echo "==> Installed. Commands: dsc-yt-t / dsc-yt-t-gui"
