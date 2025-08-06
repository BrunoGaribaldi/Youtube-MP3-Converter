import yt_dlp
import os

# Ruta completa al ffmpeg.exe (¡MODIFICALA según tu carpeta!)
FFMPEG_PATH = r"C:\Users\bruno\Downloads\ffmpeg-7.1.1-full_build\ffmpeg-7.1.1-full_build\bin\ffmpeg.exe"

def descargar_mp3(url):
    opciones = {
        'format': 'bestaudio/best',
        'ffmpeg_location': FFMPEG_PATH,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': '%(title)s.%(ext)s',
        'quiet': False,
        'noplaylist': True,  # Evita descargar listas si la URL es una playlist
    }

    with yt_dlp.YoutubeDL(opciones) as ydl:
        ydl.download([url])

def procesar_archivo(ruta_archivo):
    if not os.path.exists(ruta_archivo):
        print(f"❌ El archivo '{ruta_archivo}' no existe.")
        return

    with open(ruta_archivo, "r", encoding="utf-8") as f:
        lineas = [line.strip() for line in f if line.strip()]

    print(f"\n🔄 Descargando {len(lineas)} videos desde '{ruta_archivo}'...\n")

    for i, url in enumerate(lineas, 1):
        print(f"({i}/{len(lineas)}) ▶ Descargando: {url}")
        try:
            descargar_mp3(url)
            print("✅ Completado.\n")
        except Exception as e:
            print(f"❌ Error al descargar {url}: {e}\n")

if __name__ == "__main__":
    print("=== Descargador de YouTube a MP3 ===")
    print("1. Ingresar URL manualmente")
    print("2. Leer URLs desde un archivo (urls.txt)")
    opcion = input("Elegí una opción (1 o 2): ").strip()

    if opcion == "1":
        while True:
            url = input("\nPega la URL del video (o escribe 'salir'): ").strip()
            if not url or url.lower() == 'salir':
                print("👋 Saliendo del programa.")
                break
            try:
                descargar_mp3(url)
                print("✅ Descarga completada.\n")
            except Exception as e:
                print(f"❌ Error: {e}\n")
    elif opcion == "2":
        procesar_archivo("urls.txt")
    else:
        print("❌ Opción no válida. Cerrando.")