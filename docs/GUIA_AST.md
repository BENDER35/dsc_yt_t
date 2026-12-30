# Guía didáutica (Bable / Asturianu)

Esta guía esplica **pasu a pasu** cómo usar `dsc_yt_t` pa descargar tolos vídeos d'una canal de **YouTube** o **Twitch**.

## 1. ¿Qué fai esta ferramienta?
`dsc_yt_t` ye un programa (con ventana gráfica y con mou consola) que recibe la URL d'una canal y descarga los sos vídeos usando `yt-dlp`.

- **CLI**: afayadizu p'automatizar o usar en sirvidores/Termux.
- **GUI**: ventana cenciella pa quien prefier botones.

## 2. Requisitos
1. **Python 3.9 o superior**.
   - Windows: https://www.python.org/downloads/ (marca "Add Python to PATH").
   - Linux: `sudo apt install python3 python3-tk python3-pip` (Debian/Ubuntu).
   - macOS: `brew install python` o python.org.
2. **ffmpeg** (recomendáu): xune audiu/vídeu y permite MP3.
   - Linux: `sudo apt install ffmpeg`
   - macOS: `brew install ffmpeg`
   - Windows: `winget install Gyan.FFmpeg`
3. **yt-dlp**: `python3 -m pip install -U yt-dlp` (el script tamién tenta instalalu).

## 3. Usu en mou consola (CLI)

### 3.1 Ver ayuda
```bash
python3 src/dsc_yt_t.py --help
```

### 3.2 Comprobar que too funciona
```bash
python3 src/dsc_yt_t.py --self-test
```
Habríes ver `SELF TEST OK`.

### 3.3 Simular (nun descarga, solo llista)
```bash
python3 src/dsc_yt_t.py "https://www.youtube.com/@NASA" --dry-run -n 2
```
- `--dry-run`: nun descarga, solo amuesa.
- `-n 2`: llenda a 2 vídeos (útil pa pruebes).

### 3.4 Descargar tolos vídeos d'una canal
YouTube:
```bash
python3 src/dsc_yt_t.py "https://www.youtube.com/@NASA" -o ./los_mios_videos
```
Twitch:
```bash
python3 src/dsc_yt_t.py "https://www.twitch.tv/NOME_CANAL" -o ./los_mios_videos
```

### 3.5 Opciones útiles
- `-q 720p` : calidá máxima 720p.
- `--audio-only` : solo audiu en MP3.
- `--subs` : descarga/incrusta subtítulos.
- `--no-archive` : vuelve descargar anque yá esista.
- `--cookies cookies.txt` : pa vídeos con restricción d'edá/privaos.
- `--rate-limit 2M` : llenda la velocidá.
- `--sleep-interval 5` : posa ente descargues.

## 4. Usu en mou gráficu (GUI)
```bash
python3 src/dsc_yt_t_gui.py
```
1. Apega la URL de la canal.
2. Escueyi la carpeta de destín.
3. (Opcional) escueyi plataforma/calidá/llende.
4. Calca **Start download**.
5. Mira'l progresu nel cuadru de rexistru.

En Windows pues facer doble clic en `launchers\dsc-yt-t-gui.bat`. En macOS, en `launchers/dsc-yt-t.command`.

## 5. Per sistema operativu

### Linux
```bash
bash launchers/install-linux.sh
dsc-yt-t "https://www.youtube.com/@NASA"
# o interfaz gráfica:
dsc-yt-t-gui
```
Tamién pues xenerar/instalar el `.deb`:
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
1. Instala Python y ffmpeg.
2. Doble clic en `launchers\dsc-yt-t-gui.bat` (GUI) o usa `launchers\dsc-yt-t.bat` (CLI).

### Android (Termux) — recomendáu
1. Instala Termux dende F-Droid.
2. Dientro de Termux:
```bash
pkg install git
git clone <URL_DEL_REPO>
cd dsc_yt_t
bash launchers/install-termux.sh
dsc-yt-t "https://www.youtube.com/@NASA" -n 5
```

### Android (APK)
Mira `packaging/android/README_ANDROID.md`. Un APK nativu completu necesita una UI (Kivy/Flutter). La vía sofitada y fiable n'Android ye Termux.

### iOS
Mira `packaging/ios/README_IOS.md`. La opción práctica ye usar **a-Shell** (trai Python/ffmpeg) o **iSH** y executar el script CLI.

## 6. Ónde se guarden los vídeos
Por defeutu en `~/Downloads/dsc_yt_t/` (o `~/Descargas/dsc_yt_t/`). Dientro créase una carpeta por canal y ficheros con fecha, títulu ya id.

## 7. Problemes comunes
- **"yt-dlp not found"**: instala con `python3 -m pip install -U yt-dlp`.
- **Nun se fusiona audiu/vídeu**: instala `ffmpeg`.
- **Videu con restricción d'edá**: usa `--cookies-browser firefox` o `--cookies cookies.txt`.
- **Error 403/429**: espera un ratu, usa `--sleep-interval 5` o `--rate-limit`.
- **Twitch**: la URL de la canal conviértese automáticamente a la llingüeta de vídeos.

## 8. Nota llegal
Descarga solo conteníu propiu o con permisu. Respeta los términos de serviciu de YouTube/Twitch y la llexislación del to país.
