from newspaper import Article
from gtts import gTTS
import nltk
import os

nltk.download('punkt')

def leer_articulo(url, idioma):
    article = Article(url, language=idioma)
    article.download()
    article.parse()
    article.nlp()
    return article.text


def texto_a_audio(texto, idioma, nombre_archivo):
    if not os.path.exists("audios"):
        os.makedirs("audios")

    ruta = f"audios/{nombre_archivo}.mp3"

    # Limitar longitud para evitar errores
    texto = texto[:4500]

    tts = gTTS(text=texto, lang=idioma)
    tts.save(ruta)

    print(f"\n✅ Audio creado correctamente en: {ruta}")


def menu():
    print("\n========= TEXT TO SPEECH =========")
    print("1. Convertir artículo desde URL")
    print("2. Convertir texto manual")
    print("3. Salir")
    return input("Selecciona una opción: ")


while True:

    opcion = menu()

    if opcion == "1":
        url = input("\nPega la URL del artículo: ")
        idioma = input("Idioma (es/en/fr): ")
        nombre = input("Nombre del archivo: ")

        try:
            texto = leer_articulo(url, idioma)
            print("\nArtículo cargado correctamente ✔")
            texto_a_audio(texto, idioma, nombre)

        except Exception as e:
            print("\n❌ Error al procesar el artículo")
            print(e)


    elif opcion == "2":
        texto = input("\nPega el texto: ")
        idioma = input("Idioma (es/en/fr): ")
        nombre = input("Nombre del archivo: ")

        texto_a_audio(texto, idioma, nombre)


    elif opcion == "3":
        print("\n👋 Saliendo del programa...")
        break

    else:
        print("\n⚠ Opción inválida")
