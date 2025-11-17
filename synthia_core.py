import speech_recognition as sr
import time

COMANDOS_ACTIVACION = ["synthia", "cynthia", "cinthia", "sintia", "cintia", "sinthya", "synthya", "cynthya", "cinthya"]
COMANDOS_CIERRE = ["adios", "terminar", "adiós", "chau", "chao", "cerrar", "serrar"]

r = sr.Recognizer()
r.pause_threshold = 1.5
mic = sr.Microphone()


def generar_respuesta(pregunta):
    print(f"\nSYNTHIA piensa: Módulo de búsqueda web fuera de línea.")
    print(f"SYNTHIA dice: Entiendo que quieres saber: '{pregunta}'")
    print("(La respuesta proximamente...)")


def procesar_comando(texto_completo):
    texto_lower = texto_completo.lower()

    palabra_activacion_usada = ""
    for palabra in COMANDOS_ACTIVACION:
        if palabra in texto_lower:
            palabra_activacion_usada = palabra
            break

    if palabra_activacion_usada:
        indice = texto_lower.find(palabra_activacion_usada)

        pregunta_raw = texto_lower[indice + len(palabra_activacion_usada):].strip()

        if pregunta_raw:
            generar_respuesta(pregunta_raw)
        else:
            print("SYNTHIA dice: Sí, te escucho. ¿Qué necesitas?")


try:
    with mic as source:
        print("\n[CALIBRANDO]... Silencio por 2 segundos...")
        r.adjust_for_ambient_noise(source, duration=2)
        print("Calibración lista. El oído está activo.")

    while True:
        print("\nEscuchando (en modo de espera)...")

        try:
            with mic as source:
                audio = r.listen(source, timeout=None, phrase_time_limit=8)

            print("...Procesando audio...")
            texto = r.recognize_google(audio, language="es-ES")

            print(f"Tú dijiste: '{texto}'")

            texto_lower = texto.lower()

            if any(palabra in texto_lower for palabra in COMANDOS_CIERRE):
                print("Comando de salida detectado. Cerrando...")
                break

            if any(palabra in texto_lower for palabra in COMANDOS_ACTIVACION):
                procesar_comando(texto)

        except sr.UnknownValueError:
            print("(Audio no entendido...)")
        except sr.RequestError as e:
            print(f"(Error de conexión con Google: {e})")

except Exception as e:
    print(f"\n[ERROR CRÍTICO] No se pudo iniciar el micrófono: {e}")

print("\n--- SYNTHIA Core Desconectado ---")