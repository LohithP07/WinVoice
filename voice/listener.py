import speech_recognition as sr

recognizer = sr.Recognizer()
recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8
recognizer.phrase_time_limit = 4  # seconds (IMPORTANT)


def listen():
    with sr.Microphone() as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.3)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_whisper(
            audio,
            model="base",          # MUCH better than tiny
            language="en"
        )
        text = text.strip()
        print("🗣️ You said:", text)

        # Reject junk
        if len(text.split()) < 2:
            return ""

        return text.lower()

    except Exception as e:
        print("❌ Speech error:", e)
        return ""
