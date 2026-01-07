import speech_recognition as sr

VALID_WORDS = ["rock", "paper", "scissors", "bomb"]


def get_text_input(prompt: str) -> str:
   
    return input(prompt).strip().lower()


def get_voice_input() -> str:
   
    r = sr.Recognizer()

    # Tune recognizer for short commands
    r.energy_threshold = 200
    r.pause_threshold = 0.5
    r.non_speaking_duration = 0.3

    try:
        with sr.Microphone() as source:
            print("Listening... (say ONLY: rock / paper / scissors / bomb)")
            r.adjust_for_ambient_noise(source, duration=0.8)
            audio = r.listen(source, timeout=5, phrase_time_limit=2)

        # Keyword spotting (CRITICAL)
        text = r.recognize_sphinx(
            audio,
            keyword_entries=[(word, 1.5) for word in VALID_WORDS]
        )

        text = text.lower()
        print("Raw recognized text:", text)

        # Extract valid command
        for word in VALID_WORDS:
            if word in text:
                print("Accepted command:", word)
                return word

        return ""

    except Exception as e:
        print("Voice recognition error:", e)
        return ""
