# Didactic guide (English)

This guide explains **step by step** how to use `dsc_yt_t` to download all videos from a **YouTube** or **Twitch** channel.

## 1. What does this tool do?
`dsc_yt_t` is a program (GUI window and command-line mode) that takes a channel URL and downloads its videos using `yt-dlp`.

- **CLI**: best for automation, servers, or Termux.
- **GUI**: simple window for point-and-click use.

## 2. Requirements
1. **Python 3.9+**.
   - Windows: https://www.python.org/downloads/ (check "Add Python to PATH").
   - Linux: `sudo apt install python3 python3-tk python3-pip` (Debian/Ubuntu).
   - macOS: `brew install python` or python.org.
2. **ffmpeg** (recommended): merges audio/video and enables MP3.
   - Linux: `sudo apt install ffmpeg`
   - macOS: `brew install ffmpeg`
   - Windows: `winget install Gyan.FFmpeg`
3. **yt-dlp**: `python3 -m pip install -U yt-dlp` (the script can also try to install it).

## 3. Command-line (CLI) usage

### 3.1 Show help
```bash
python3 src/dsc_yt_t.py --help
```

### 3.2 Verify everything works
```bash
python3 src/dsc_yt_t.py --self-test
```
You should see `SELF TEST OK`.

### 3.3 Dry run (list only, no download)
```bash
python3 src/dsc_yt_t.py "https://www.youtube.com/@NASA" --dry-run -n 2
```
- `--dry-run`: lists only.
- `-n 2`: limit to 2 videos (useful for testing).

### 3.4 Download all videos from a channel
YouTube:
```bash
python3 src/dsc_yt_t.py "https://www.youtube.com/@NASA" -o ./my_videos
```
Twitch:
```bash
python3 src/dsc_yt_t.py "https://www.twitch.tv/CHANNEL_NAME" -o ./my_videos
```

### 3.5 Useful options
- `-q 720p`: max 720p quality.
- `--audio-only`: MP3 audio only.
- `--subs`: download/embed subtitles.
- `--no-archive`: re-download even if already present.
- `--cookies cookies.txt`: for age-gated/private content.
- `--rate-limit 2M`: limit speed.
- `--sleep-interval 5`: pause between downloads.

## 4. Graphical (GUI) usage
```bash
python3 src/dsc_yt_t_gui.py
```
1. Paste the channel URL.
2. Choose the output folder.
3. (Optional) pick platform/quality/limit.
4. Click **Start download**.
5. Watch progress in the log box.

On Windows, double-click `launchers\dsc-yt-t-gui.bat`. On macOS, `launchers/dsc-yt-t.command`.

## 5. Per platform

### Linux
```bash
bash launchers/install-linux.sh
dsc-yt-t "https://www.youtube.com/@NASA"
# or GUI:
dsc-yt-t-gui
```
You can also build/install the `.deb`:
```bash
bash packaging/build_linux_deb.sh
sudo dpkg -i dist/dsc-yt-t_1.0.0_all.deb
```

### macOS
```bash
bash launchers/install-macos.sh
dsc-yt-t "https://www.youtube.com/@NASA"
```

### Windows
1. Install Python and ffmpeg.
2. Double-click `launchers\dsc-yt-t-gui.bat` (GUI) or use `launchers\dsc-yt-t.bat` (CLI).

### Android (Termux) — recommended
1. Install Termux from F-Droid.
2. Inside Termux:
```bash
pkg install git
git clone <REPO_URL>
cd dsc_yt_t
bash launchers/install-termux.sh
dsc-yt-t "https://www.youtube.com/@NASA" -n 5
```

### Android (APK)
See `packaging/android/README_ANDROID.md`. A full native APK requires a UI (Kivy/Flutter). The supported reliable path on Android is Termux.

### iOS
See `packaging/ios/README_IOS.md`. The practical option is **a-Shell** (ships Python/ffmpeg) or **iSH** and run the CLI script.

## 6. Where videos are saved
By default under `~/Downloads/dsc_yt_t/` (or `~/Descargas/dsc_yt_t/`). A folder per channel is created, with files named by date, title and id.

## 7. Common issues
- **"yt-dlp not found"**: install with `python3 -m pip install -U yt-dlp`.
- **Audio/video not merged**: install `ffmpeg`.
- **Age-restricted video**: use `--cookies-browser firefox` or `--cookies cookies.txt`.
- **403/429 errors**: wait, use `--sleep-interval 5` or `--rate-limit`.
- **Twitch**: the channel URL is automatically normalized to the videos tab.

## 8. Legal note
Only download content you own or have permission to download. Respect YouTube/Twitch Terms of Service and your local laws.
