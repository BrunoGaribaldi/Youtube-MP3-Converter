# YouTube a MP3

Script de Python que baja el audio de videos de YouTube y lo guarda en MP3. Las URL se
pueden pegar una por una o cargar todas juntas desde un archivo.

## Cómo funciona

1. [yt-dlp](https://github.com/yt-dlp/yt-dlp) descarga la mejor pista de audio disponible
   del video. Si la URL es de una lista de reproducción, baja solo el video indicado.
2. [FFmpeg](https://ffmpeg.org/) convierte esa pista a MP3 a 192 kbps.
3. El archivo se guarda en la carpeta actual con el título del video como nombre.

Si una descarga falla, el script muestra el error y sigue con la siguiente URL.

## Requisitos

- Python 3
- yt-dlp: `pip install yt-dlp`
- FFmpeg instalado. En `convertidor.py`, `FFMPEG_PATH` tiene que apuntar al ejecutable
  (en Windows, la ruta a `ffmpeg.exe`; en Linux suele ser `/usr/bin/ffmpeg`).

## Uso

```bash
python convertidor.py
```

El programa ofrece dos modos:

- **1. Ingresar URL manualmente:** pide una URL, la descarga y pide la siguiente. Se sale
  con `salir` o con una línea vacía.
- **2. Leer URLs desde un archivo:** descarga todas las URL de `urls.txt`, una por línea,
  y muestra el avance (por ejemplo, `(3/21)`).

Usalo solo con contenido que tengas derecho a descargar.
