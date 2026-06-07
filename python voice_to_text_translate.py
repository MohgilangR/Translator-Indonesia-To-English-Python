import speech_recognition as sr
from googletrans import Translator
import asyncio

recognizer = sr.Recognizer()
translator = Translator()
async def main():
    while True:
        with sr.Microphone() as source:
            print("Silakan bicara dalam Bahasa Indonesia...")
            audio = recognizer.listen(source)
        try:
            text_id = recognizer.recognize_google(audio, language="id-ID")
            print(f"Teks (ID): {text_id}")
            translation = await translator.translate(text_id, src="id", dest="en")
            print(f"Hasil terjemahan (EN): {translation.text}")
        except sr.UnknownValueError:
            print("Suara tidak dikenali.")
        except sr.RequestError as e:
            print(f"Error dari Google API: {e}")

asyncio.run(main())