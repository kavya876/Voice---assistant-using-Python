import speech_recognition as sr
import pyttsx3
from textblob import TextBlob

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

recognizer = sr.Recognizer()

with sr.Microphone() as source:
    recognizer.adjust_for_ambient_noise(source, duration=1)
    print("Speak your sentence after the beep...")
    print("Listening...")
    audio = recognizer.listen(source, timeout=10, phrase_time_limit=15)

try:
    text = recognizer.recognize_google(audio)

    print("You Said:")
    print(text)

    corrected = str(TextBlob(text).correct())

    print("\nCorrected Sentence:")
    print(corrected)

    speak(corrected)

except Exception:
    print("Sorry, I couldn't understand.")