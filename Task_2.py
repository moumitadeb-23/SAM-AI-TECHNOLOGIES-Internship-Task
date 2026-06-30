# ==========================================================
#         🤖 NOVA AI - Interactive Python Voice Assistant
# ==========================================================

import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import wikipedia
import pywhatkit
import os

# ---------------------------
# Text to Speech Engine
# ---------------------------
engine = pyttsx3.init()
engine.setProperty('rate', 170)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(text):
    print(f"\n🤖 Nova AI : {text}")
    engine.say(text)
    engine.runAndWait()

# ---------------------------
# Listen Function
# ---------------------------
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("🧠 Recognizing...")
        command = recognizer.recognize_google(audio)
        print("👤 You :", command)
        return command.lower()

    except:
        speak("Sorry, I didn't catch that.")
        return ""

# ---------------------------
# Welcome Screen
# ---------------------------
print("="*60)
print("🤖✨      WELCOME TO NOVA AI VOICE ASSISTANT      ✨🤖")
print("="*60)

speak("Hello! I am Nova AI. How can I help you today?")

# ---------------------------
# Main Loop
# ---------------------------
while True:

    command = listen()

    if "hello" in command:
        speak("Hello! Nice to meet you.")

    elif "your name" in command:
        speak("My name is Nova AI. Your personal Python Voice Assistant.")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}")

    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {today}")

    elif "wikipedia" in command:
        speak("Searching Wikipedia...")
        command = command.replace("wikipedia", "")
        result = wikipedia.summary(command, sentences=2)
        speak(result)

    elif "google" in command:
        speak("Opening Google.")
        webbrowser.open("https://www.google.com")

    elif "youtube" in command:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")

    elif "play" in command:
        song = command.replace("play", "")
        speak(f"Playing {song} on YouTube")
        pywhatkit.playonyt(song)

    elif "notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    elif "exit" in command or "bye" in command:
        speak("Goodbye! Have a wonderful day.")
        break

    elif command != "":
        speak("Sorry, I don't know that command yet.")