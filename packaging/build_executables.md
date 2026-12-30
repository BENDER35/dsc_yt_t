# Building native executables

Native executables are built with PyInstaller. Build on the target OS for best results.

## Linux
```bash
python3 -m pip install pyinstaller yt-dlp
pyinstaller --onefile --name dsc-yt-t-linux-x86_64 src/dsc_yt_t.py
pyinstaller --onefile --windowed --name dsc-yt-t-gui-linux-x86_64 src/dsc_yt_t_gui.py
```

## Windows (PowerShell)
```powershell
py -3 -m pip install pyinstaller yt-dlp
py -3 -m PyInstaller --onefile --name dsc-yt-t-windows-x86_64.exe src\dsc_yt_t.py
py -3 -m PyInstaller --onefile --windowed --name dsc-yt-t-gui-windows-x86_64.exe src\dsc_yt_t_gui.py
```

## macOS
```bash
python3 -m pip install pyinstaller yt-dlp
pyinstaller --onefile --name dsc-yt-t-macos-x86_64 src/dsc_yt_t.py
pyinstaller --onefile --windowed --name dsc-yt-t-gui-macos-x86_64 src/dsc_yt_t_gui.py
```

The GitHub Actions `release.yml` workflow builds these automatically on tag push.
