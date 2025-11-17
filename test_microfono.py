import speech_recognition as sr

r = sr.Recognizer()

print("Iniciando script de audio...")
print("Usando el micrófono por defecto de Windows.")

try:
    with sr.Microphone() as source:
        print("\n[PASO 1] Calibrando...")
        r.adjust_for_ambient_noise(source, duration=2)
        print("Calibración completada. Puedes hablar.")

    print("\n[PASO 2] Di algo claramente. Tienes 5 segundos para hablar...")

    with sr.Microphone() as source:
        audio_data = r.listen(source, timeout=5, phrase_time_limit=5)
        print("...Procesando audio...")


    texto = r.recognize_google(audio_data, language="es-ES")

    print("\n[PASO 3] ¡Éxito! Google transcribió:")
    print(f"Tú dijiste: '{texto}'")

except sr.WaitTimeoutError:
    print("\n[ERROR] No se detectó audio (timeout). ¿El micrófono está conectado?")
except sr.UnknownValueError:
    print("\n[ERROR] Google no pudo entender el audio.")
except sr.RequestError as e:
    print(f"\n[ERROR] No se pudo conectar con el servicio de Google; {e}")
except Exception as e:
    print(f"\n[ERROR INESPERADO] {e}")

print("\n--- Script finalizado ---")