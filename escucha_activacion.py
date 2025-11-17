import speech_recognition as sr
import time

COMANDOS_ACTIVACION = ["synthia", "cynthia", "cinthia", "sintia", "cintia", "sinthya", "synthya", "cynthya", "cinthya"]
COMANDOS_CIERRE = ["adios", "terminar", "adiós", "chau", "chao", "cerrar", "serrar"]

r = sr.Recognizer()
mic = sr.Microphone()

print("Iniciando Oído Activo...")
print(f"Palabras de activación: {COMANDOS_ACTIVACION}")
print("Di 'adiós' o 'terminar' para detener el programa.")

try:
    with mic as source:
        print("\n[CALIBRANDO]... Silencio por 2 segundos...")
        r.adjust_for_ambient_noise(source, duration=2)
        print("Calibración lista. El oído está activo.")

    while True:
        print("\nEscuchando...")

        try:
            with mic as source:
                audio = r.listen(source, timeout=None, phrase_time_limit=5)

            print("...Procesando audio...")
            texto = r.recognize_google(audio, language="es-ES")

            print(f"🗣️  Tú dijiste: '{texto}'")

            texto_lower = texto.lower()

            if any(palabra in texto_lower for palabra in COMANDOS_ACTIVACION):
                print("¡Comando de activación 'SYNTHIA' detectado!")

            if any(palabra in texto_lower for palabra in COMANDOS_CIERRE):
                print("Comando de salida detectado. Cerrando el oído...")
                break

        except sr.UnknownValueError:
            print("(Audio no entendido... volviendo a escuchar)")
        except sr.WaitTimeoutError:
            print("(Tiempo de espera agotado)")
        except sr.RequestError as e:
            print(f"(Error de conexión con Google: {e})")

except Exception as e:
    print(f"\n[ERROR CRÍTICO] No se pudo iniciar el micrófono: {e}")

print("\n--- Oído Activo Desconectado ---")