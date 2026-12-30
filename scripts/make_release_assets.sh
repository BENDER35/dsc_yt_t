#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VER="${1:-1.0.0}"
DIST="$ROOT/dist"
mkdir -p "$DIST"

echo "==> Building source zip..."
rm -f "$DIST/dsc-yt-t_${VER}_source.zip"
( cd "$ROOT" && zip -r "$DIST/dsc-yt-t_${VER}_source.zip" . \
  -x '*.git*' 'dist/*' '*' '*/__pycache__/*' '.venv/*' '*.pyc' )

echo "==> Building deb..."
bash "$ROOT/packaging/build_linux_deb.sh"

echo "==> Building linux portable tar.gz..."
PORT="$DIST/portable"
rm -rf "$PORT"
mkdir -p "$PORT/dsc-yt-t"
cp -r "$ROOT/src" "$ROOT/launchers" "$ROOT/docs" "$ROOT/README.md" "$ROOT/LICENSE" "$ROOT/requirements.txt" "$PORT/dsc-yt-t/"
tar -czf "$DIST/dsc-yt-t_${VER}_linux_portable.tar.gz" -C "$PORT" dsc-yt-t
rm -rf "$PORT"

echo "==> Building windows portable zip..."
WIN="$DIST/win/dsc-yt-t"
rm -rf "$DIST/win"
mkdir -p "$WIN"
cp -r "$ROOT/src" "$ROOT/launchers" "$ROOT/docs" "$ROOT/README.md" "$ROOT/LICENSE" "$ROOT/requirements.txt" "$WIN/"
( cd "$DIST/win" && zip -r "$DIST/dsc-yt-t_${VER}_windows_portable.zip" dsc-yt-t )
rm -rf "$DIST/win"

echo "==> Building macos portable zip..."
MAC="$DIST/mac/dsc-yt-t"
rm -rf "$DIST/mac"
mkdir -p "$MAC"
cp -r "$ROOT/src" "$ROOT/launchers" "$ROOT/docs" "$ROOT/README.md" "$ROOT/LICENSE" "$ROOT/requirements.txt" "$MAC/"
( cd "$DIST/mac" && zip -r "$DIST/dsc-yt-t_${VER}_macos_portable.zip" dsc-yt-t )
rm -rf "$DIST/mac"

echo "==> Building python sdist/wheel (if build module available)..."
if python3 -m build --version >/dev/null 2>&1; then
  python3 -m build --outdir "$DIST/python" "$ROOT" || true
else
  echo "python build module not installed; skipping wheel/sdist."
fi

echo "==> Assets in $DIST:"
ls -lh "$DIST"
