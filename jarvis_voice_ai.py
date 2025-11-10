import speech_recognition as sr
import pyttsx3
import wikipedia
import subprocess
import os
import platform
import time
import webbrowser
import urllib.parse

# ---------- Initialize Voice ----------
engine = pyttsx3.init()
engine.setProperty("rate", 165)
engine.setProperty("volume", 2.0)

def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

# ---------- Listen to User ----------
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        r.pause_threshold = 1
        audio = r.listen(source, phrase_time_limit=7)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"You said: {query}")
        return query.lower()
    except Exception:
        speak("Sorry, I didn’t catch that. Please say again.")
        return ""

# ---------- Wikipedia Search ----------
def search_wikipedia(query):
    try:
        speak(f"Searching Wikipedia for {query}...")
        result = wikipedia.summary(query, sentences=3)
        speak(result)
    except wikipedia.DisambiguationError:
        speak("That topic has many meanings. Please be specific.")
    except wikipedia.PageError:
        speak("Sorry, I couldn’t find any results.")
    except Exception as e:
        speak(f"An error occurred: {e}")

# ---------- Open App ----------
def open_app(app_name):
    system = platform.system()
    app_name = app_name.lower().strip()

    if system == "Windows":
        paths = {
            "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
            "excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
            "vscode": r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe",
            "paint": "mspaint.exe",
            "cmd": "cmd.exe",
            "explorer": "explorer.exe"
        }

        if app_name in paths and os.path.exists(os.path.expandvars(paths[app_name])):
            subprocess.Popen(os.path.expandvars(paths[app_name]))
            speak(f"Opening {app_name}")
        else:
            try:
                subprocess.Popen(f"start {app_name}", shell=True)
                speak(f"Trying to open {app_name}")
            except Exception as e:
                speak(f"Failed to open {app_name}: {e}")

    else:
        speak("App opening currently works only on Windows.")

# ---------- Play on YouTube ----------
def play_on_youtube(topic):
    try:
        speak(f"Playing {topic} on YouTube...")
        query = urllib.parse.quote(topic)
        url = f"https://www.youtube.com/results?search_query={query}"
        webbrowser.open(url)
    except Exception as e:
        speak(f"Unable to open YouTube: {e}")

# ---------- Main Loop ----------
def main():
    speak("Hello! I am Jarvis. How can I help you?")

    while True:
        query = listen()

        if "wikipedia" in query:
            topic = query.replace("wikipedia", "").strip()
            if topic:
                search_wikipedia(topic)
            else:
                speak("Please tell me what to search on Wikipedia.")

        elif "open" in query:
            app = query.replace("open", "").strip()
            if app:
                open_app(app)
            else:
                speak("Please tell me which app to open.")

        elif "youtube" in query or "play" in query:
            topic = query.replace("youtube", "").replace("play", "").strip()
            if topic:
                play_on_youtube(topic)
            else:
                speak("Please tell me what to play on YouTube.")

        elif "time" in query:
            current_time = time.strftime("%I:%M %p")
            speak(f"The time is {current_time}")

        elif "exit" in query or "quit" in query or "stop" in query:
            speak("Goodbye! Have a great day.")
            break

        elif query != "":
            speak("Sorry, I didn’t understand that command.")

# ---------- Run Assistant ----------
if __name__ == "__main__":
    main()


