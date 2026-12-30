# Guía didáctica (Español)

Esta guía explica **paso a paso** cómo usar `dsc_yt_t` para descargar todos los vídeos de un canal de **YouTube** o **Twitch**.

## 1. ¿Qué hace esta herramienta?
`dsc_yt_t` es un programa (con ventana gráfica y con modo consola) que recibe la URL de un canal y descarga sus vídeos usando `yt-dlp`.

- **CLI**: ideal para automatizar o usar en servidores/Termux.
- **GUI**: ventana sencilla para quien prefiere botones.

## 2. Requisitos
1. **Python 3.9 o superior**.
   - Windows: https://www.python.org/downloads/ (marca "Add Python to PATH").
   - Linux: `sudo apt install python3 python3-tk python3-pip` (Debian/Ubuntu).
   - macOS: `brew install python` o python.org.
2. **ffmpeg** (recomendado): une audio/vídeo y permite MP3.
   - Linux: `sudo apt install ffmpeg`
   - macOS: `brew install ffmpeg`
   - Windows: `winget install Gyan.FFmpeg`
3. **yt-dlp**: `python3 -m pip install -U yt-dlp` (el script también intenta instalarlo).

## 3. Uso en modo consola (CLI)

### 3.1 Ver ayuda
```bash
python3 src/dsc_yt_t.py --help
```

### 3.2 Probar que todo funciona
```bash
python3 src/dsc_yt_t.py --self-test
```
Deberías ver `SELF TEST OK`.

### 3.3 Simular (no descarga, solo lista)
```bash
python3 src/dsc_yt_t.py "https://www.youtube.com/@NASA" --dry-run -n 2
```
- `--dry-run`: no descarga, solo muestra.
- `-n 2`: limita a 2 vídeos (útil para pruebas).

### 3.4 Descargar todos los vídeos de un canal
YouTube:
```bash
python3 src/dsc_yt_t.py "https://www.youtube.com/@NASA" -o ./mis_videos
```
Twitch:
```bash
python3 src/dsc_yt_t.py "https://www.twitch.tv/NOMBRE_CANAL" -o ./mis_videos
```

### 3.5 Opciones útiles
- `-q 720p` : calidad máxima 720p.
- `--audio-only` : solo audio en MP3.
- `--subs` : descarga/incrusta subtítulos.
- `--no-archive` : vuelve a descargar aunque ya exista.
- `--cookies cookies.txt` : para vídeos con restricción de edad/privados.
- `--rate-limit 2M` : limita velocidad.
- `--sleep-interval 5` : pausa entre descargas.

## 4. Uso en modo gráfico (GUI)
```bash
python3 src/dsc_yt_t_gui.py
```
1. Pega la URL del canal.
2. Elige la carpeta de destino.
3. (Opcional) elige plataforma/calidad/límite.
4. Pulsa **Start download**.
5. Mira el progreso en el cuadro de registro.

En Windows puedes hacer doble clic en `launchers\dsc-yt-t-gui.bat`. En macOS, en `launchers/dsc-yt-t.command`.

## 5. Por sistema operativo

### Linux
```bash
bash launchers/install-linux.sh
dsc-yt-t "https://www.youtube.com/@NASA"
# o interfaz gráfica:
dsc-yt-t-gui
```
También puedes generar/instalar el `.deb`:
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

### Android (Termux) — recomendado
1. Instala Termux desde F-Droid.
2. Dentro de Termux:
```bash
pkg install git
git clone <URL_DEL_REPO>
cd dsc_yt_t
bash launchers/install-termux.sh
dsc-yt-t "https://www.youtube.com/@NASA" -n 5
```

### Android (APK)
Ver `packaging/android/README_ANDROID.md`. Un APK nativo completo requiere una UI (Kivy/Flutter). La vía soportada y fiable en Android es Termux.

### iOS
Ver `packaging/ios/README_IOS.md`. La opción práctica es usar **a-Shell** (tiene Python/ffmpeg) o **iSH** y ejecutar el script CLI.

## 6. Dónde se guardan los vídeos
Por defecto en `~/Downloads/dsc_yt_t/` (o `~/Descargas/dsc_yt_t/`). Dentro se crea una carpeta por canal y archivos con fecha, título e id.

## 7. Problemas comunes
- **"yt-dlp not found"**: instala con `python3 -m pip install -U yt-dlp`.
- **No se fusiona audio/vídeo**: instala `ffmpeg`.
- **Vídeo con restricción de edad**: usa `--cookies-browser firefox` o `--cookies cookies.txt`.
- **Error 403/429**: espera un rato, usa `--sleep-interval 5` o `--rate-limit`.
- **Twitch**: la URL del canal se convierte automáticamente a la pestaña de vídeos.

## 8. Nota legal
Descarga solo contenido propio o con permiso. Respeta los términos de servicio de YouTube/Twitch y la legislación de tu país.
