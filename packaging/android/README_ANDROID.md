# Android packaging notes

Two supported options:

## 1) Termux (recommended, full CLI)
- Install Termux (F-Droid).
- Run: `bash launchers/install-termux.sh`
- Use: `dsc-yt-t <channel_url>`

This gives the full functionality (yt-dlp + ffmpeg) with minimal friction.

## 2) APK (experimental)
A full native GUI APK would require a Kivy/Flutter UI. The included `packaging/buildozer.spec` is a starting point
for packaging the Python code with Buildozer on Linux. For a production APK, wrap the core in a Kivy UI and build with:

```bash
pip install buildozer
buildozer -v android debug
```

Because ffmpeg/yt-dlp runtime on Android varies by device, the Termux path is the reliable supported method.
