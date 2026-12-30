# Buildozer spec for Android APK (Kivy/GUI wrapper not used; this packages a simple console app wrapper).
# NOTE: A full native Android GUI would require a Kivy/Flutter rewrite. This APK packages the Python
# script for use via Termux-style environments or as a minimal packaged Python app.
# Recommended on Android: use Termux + launchers/install-termux.sh for full functionality.

[app]
title = dsc_yt_t
package.name = dsc_yt_t
package.domain = org.dscytt
source.dir = .
source.include_exts = py,md,txt,sh
version = 1.0.0
requirements = python3,yt-dlp
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 33
android.minapi = 24
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 0
