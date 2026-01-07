import pyttsx3

_engine = pyttsx3.init()

def speak(text: str):
    _engine.say(text)
    _engine.runAndWait()
