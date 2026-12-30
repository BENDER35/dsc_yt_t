#!/data/data/com.termux/files/usr/bin/bash
# Install dsc_yt_t in Termux (Android)
set -euo pipefail
echo "==> Updating Termux packages..."
pkg update -y || true
pkg install -y python ffmpeg git
python -m pip install --upgrade pip yt-dlp

INSTALL_DIR="$HOME/dsc_yt_t"
if [ -d "$INSTALL_DIR/.git" ]; then
  echo "==> Updating existing install..."
  git -C "$INSTALL_DIR" pull --ff-only || true
else
  echo "==> Installing to $INSTALL_DIR ..."
  mkdir -p "$INSTALL_DIR"
fi

# If running from a cloned repo, copy files; otherwise user should git clone.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
if [ -f "$ROOT/src/dsc_yt_t.py" ]; then
  cp -r "$ROOT/src" "$ROOT/launchers" "$ROOT/requirements.txt" "$INSTALL_DIR/" 2>/dev/null || true
fi

BIN="$PREFIX/bin/dsc-yt-t"
cat > "$BIN" << 'WRAP'
#!/data/data/com.termux/files/usr/bin/bash
exec python "$HOME/dsc_yt_t/src/dsc_yt_t.py" "$@"
WRAP
chmod +x "$BIN"

echo "==> Done. Run: dsc-yt-t <channel_url>"
echo "Example: dsc-yt-t https://www.youtube.com/@NASA -n 5"
