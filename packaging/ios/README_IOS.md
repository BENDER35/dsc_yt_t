# iOS notes

iOS does not allow arbitrary background download/ffmpeg execution in the same way as desktop. Two realistic options:

## 1) iSH / a-Shell (recommended for power users)
- Install **a-Shell** or **iSH** from the App Store.
- Install Python and pip inside the shell, then run:
  ```sh
  pip install yt-dlp
  python3 src/dsc_yt_t.py <channel_url>
  ```
- Note: ffmpeg availability depends on the shell app; for full merging, use a-Shell which bundles ffmpeg.

## 2) Shortcuts + Pythonista (GUI-like)
- Use the Shortcuts app to prompt for URL/output and invoke the script via Pythonista/a-Shell URL schemes.

## 3) Native iOS app (future)
A native SwiftUI app would need to embed a Python runtime or reimplement the logic and use an ffmpeg kit; this is
out of scope for this repo but the core logic is isolated in `src/dsc_yt_t.py`.
