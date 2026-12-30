#!/usr/bin/env bash
set -euo pipefail
echo "==> Installing dsc_yt_t (Linux)"
if command -v apt-get >/dev/null 2>&1; then
  sudo apt-get update
  sudo apt-get install -y python3 python3-tk python3-pip ffmpeg
elif command -v dnf >/dev/null 2>&1; then
  sudo dnf install -y python3 python3-tkinter python3-pip ffmpeg
elif command -v pacman >/dev/null 2>&1; then
  sudo pacman -Sy --noconfirm python python-pip tk ffmpeg
elif command -v zypper >/dev/null 2>&1; then
  sudo zypper install -y python3 python3-tk python3-pip ffmpeg
else
  echo "Please install python3, tkinter, pip and ffmpeg using your package manager."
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

DESKTOP="$HOME/.local/share/applications/dsc-yt-t.desktop"
cat > "$DESKTOP" << EOF
[Desktop Entry]
Type=Application
Name=dsc_yt_t
Comment=Download all videos from a YouTube or Twitch channel
Exec=$HOME/.local/bin/dsc-yt-t-gui
Terminal=false
Categories=Network;Utility;
EOF

echo "==> Installed. Commands: dsc-yt-t / dsc-yt-t-gui"
echo "Make sure ~/.local/bin is in your PATH."
