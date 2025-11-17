import speech_recognition as sr
import time

r = sr.Recognizer()
mic = sr.Microphone()

print("Iniciando Oído Activo (Misión 4.3)...")
print("Este script escuchará continuamente.")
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

            print(f"Tú dijiste: '{texto}'")

            texto_lower = texto.lower()

            if "synthia" in texto_lower:
                print("¡Comando de activación detectado!")

            if "adiós" in texto_lower or "terminar" in texto_lower:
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