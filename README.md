# dsc_yt_t

Download **all videos** from a **YouTube** or **Twitch** channel — with a **CLI** and a simple **GUI**.

- Cross-platform: **Windows, Linux, macOS, Android (Termux / APK packaging notes), iOS (a-Shell/iSH notes)**
- Powered by [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) (handles YouTube & Twitch channel extraction)
- Resumable: keeps a download archive so already-downloaded videos are skipped
- Formats: best video, 1080p/720p/480p, or audio-only (mp3)
- Real test included (`--self-test` and a dry-run/real download smoke test)

> **Legal note:** Only download content you own or have permission to download. Respect each platform's Terms of Service and local laws.

---

## Features
- Download an entire channel (uploads/videos tab) from YouTube or Twitch
- GUI (Tkinter) and CLI
- Output folder selection
- Quality selection, audio-only, subtitles, rate limit, cookies
- Dry-run mode to list videos without downloading
- `--max-videos N` for testing
- Archive file to avoid re-downloading

## Quick start

### 1) Requirements
- Python **3.9+**
- `ffmpeg` (recommended, for merging audio/video and mp3 conversion)
- `yt-dlp` (the script can auto-install it via pip; or install manually)

Install yt-dlp manually:
```bash
python3 -m pip install -U yt-dlp
```

### 2) CLI
```bash
# Show help
python3 src/dsc_yt_t.py --help

# Self test (checks yt-dlp + URL normalization)
python3 src/dsc_yt_t.py --self-test

# Dry run (list first 2 videos, no download)
python3 src/dsc_yt_t.py "https://www.youtube.com/@NASA" --dry-run -n 2

# Download all videos from a YouTube channel
python3 src/dsc_yt_t.py "https://www.youtube.com/@NASA" -o ./downloads

# Download all videos from a Twitch channel
python3 src/dsc_yt_t.py "https://www.twitch.tv/<channel>" -o ./downloads

# Audio only (mp3)
python3 src/dsc_yt_t.py "https://www.youtube.com/@NASA" --audio-only -o ./downloads

# Limit quality and number
python3 src/dsc_yt_t.py "https://www.youtube.com/@NASA" -q 720p -n 10 -o ./downloads
```

### 3) GUI
```bash
python3 src/dsc_yt_t_gui.py
```
Enter the channel URL, pick an output folder, and click **Start download**.

## Platform-specific launchers / install

| Platform | CLI | GUI | Install |
|---|---|---|---|
| Linux | `launchers/dsc-yt-t.sh` | `launchers/dsc-yt-t-gui.sh` | `launchers/install-linux.sh` |
| macOS | `launchers/dsc-yt-t.sh` | `launchers/dsc-yt-t.command` (double-click) | `launchers/install-macos.sh` |
| Windows | `launchers/dsc-yt-t.bat` / `.ps1` | `launchers/dsc-yt-t-gui.bat` | install Python from python.org |
| Android (Termux) | `bash launchers/install-termux.sh` | (CLI) | see `packaging/android/README_ANDROID.md` |
| Android (APK) | - | - | see `packaging/android/README_ANDROID.md` (Buildozer notes) |
| iOS | a-Shell/iSH | Shortcuts/a-Shell | see `packaging/ios/README_IOS.md` |

### Linux (.deb)
```bash
bash packaging/build_linux_deb.sh
sudo dpkg -i dist/dsc-yt-t_1.0.0_all.deb
```

### Android (Termux) - recommended
```bash
pkg install git
git clone <this-repo>
cd dsc_yt_t
bash launchers/install-termux.sh
dsc-yt-t "https://www.youtube.com/@NASA" -n 5
```

### Windows
1. Install Python 3.9+ from https://www.python.org/downloads/ (check "Add Python to PATH").
2. Install ffmpeg (https://www.gyan.dev/ffmpeg/builds/ or `winget install Gyan.FFmpeg`).
3. Double-click `launchers\dsc-yt-t-gui.bat` or run:
   ```bat
   py -3 src\dsc_yt_t.py "https://www.youtube.com/@NASA"
   ```

## How it works
The tool builds a `yt-dlp` command with safe defaults:
- `--ignore-errors --continue` to keep going on failures
- `--download-archive` to skip already downloaded videos
- output template: `<output>/<channel>/<YYYY-MM-DD>_<title>_[id].ext`
- Twitch channel roots are normalized to `/videos?filter=all&sort=time`

## Useful options
- `-o, --output DIR` : output directory
- `-p, --platform {auto,youtube,twitch}` : platform hint
- `-n, --max-videos N` : limit (handy for testing)
- `-q, --quality` : `best|1080p|720p|480p|audio|<yt-dlp format>`
- `--audio-only` : mp3
- `--subs` : download/embed subtitles
- `--dry-run` : list only
- `--cookies cookies.txt` / `--cookies-browser firefox` : for private/age-gated content
- `--rate-limit 2M` / `--sleep-interval 5`
- Extra yt-dlp args: `dsc-yt-t URL -- --some-yt-dlp-flag`

## Project layout
```
src/                 # Python source (CLI + GUI)
launchers/           # OS launchers/installers
packaging/           # deb/buildozer/iOS notes
docs/                # Guides (ES/EN/Bable)
.github/workflows/   # CI / mirror workflow
scripts/             # mirror scripts
```

## Mirrors & CI
- GitHub Actions workflow mirrors `main`/tags to GitLab (see `docs/MIRRORING.md`).
- A local bidirectional mirror script is provided: `scripts/bidirectional-mirror.sh`.

## Development / test
```bash
python3 src/dsc_yt_t.py --self-test
python3 src/dsc_yt_t.py "https://www.youtube.com/@NASA" --dry-run -n 2 -o /tmp/test
python3 src/dsc_yt_t.py "https://www.youtube.com/watch?v=jNQXAC9IVRw" --audio-only -n 1 -o /tmp/test
```

## License
MIT (see `LICENSE`).
