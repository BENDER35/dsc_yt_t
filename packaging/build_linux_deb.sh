#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VER="1.0.0"
PKGNAME="dsc-yt-t"
BUILD="$ROOT/dist/deb"
rm -rf "$BUILD"
mkdir -p "$BUILD/DEBIAN" "$BUILD/usr/lib/$PKGNAME" "$BUILD/usr/bin" "$BUILD/usr/share/applications" "$BUILD/usr/share/doc/$PKGNAME"
cp -r "$ROOT/src" "$ROOT/requirements.txt" "$ROOT/README.md" "$ROOT/LICENSE" "$BUILD/usr/lib/$PKGNAME/"
cp -r "$ROOT/docs" "$BUILD/usr/share/doc/$PKGNAME/"

cat > "$BUILD/usr/bin/dsc-yt-t" << 'EOF'
#!/usr/bin/env bash
exec python3 /usr/lib/dsc-yt-t/src/dsc_yt_t.py "$@"
EOF
cat > "$BUILD/usr/bin/dsc-yt-t-gui" << 'EOF'
#!/usr/bin/env bash
exec python3 /usr/lib/dsc-yt-t/src/dsc_yt_t_gui.py "$@"
EOF
chmod +x "$BUILD/usr/bin/dsc-yt-t" "$BUILD/usr/bin/dsc-yt-t-gui"

cat > "$BUILD/usr/share/applications/dsc-yt-t.desktop" << 'EOF'
[Desktop Entry]
Type=Application
Name=dsc_yt_t
Comment=Download all videos from a YouTube or Twitch channel
Exec=dsc-yt-t-gui
Terminal=false
Categories=Network;Utility;
EOF

cat > "$BUILD/DEBIAN/control" << EOF
Package: $PKGNAME
Version: $VER
Section: utils
Priority: optional
Architecture: all
Depends: python3 (>= 3.9), python3-tk, python3-pip, ffmpeg
Maintainer: dsc_yt_t contributors <noreply@example.com>
Description: Download all videos from a YouTube or Twitch channel
 Cross-platform tool (CLI + GUI) that uses yt-dlp to download all videos
 from a YouTube or Twitch channel.
EOF

mkdir -p "$ROOT/dist"
dpkg-deb --build "$BUILD" "$ROOT/dist/${PKGNAME}_${VER}_all.deb"
echo "Built $ROOT/dist/${PKGNAME}_${VER}_all.deb"
