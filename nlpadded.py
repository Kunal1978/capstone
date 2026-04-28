import os
import json
import time
import pyautogui
import webbrowser
import re

import pyttsx3
import whisper
import pyaudio
import wave
from youtubesearchpython import VideosSearch

# =========================
# 🔊 TEXT TO SPEECH
# =========================
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# =========================
# 🎤 WHISPER
# =========================
model = whisper.load_model("base")

def record_audio(filename="temp.wav", duration=3):
    chunk = 1024
    format = pyaudio.paInt16
    channels = 1
    rate = 16000

    p = pyaudio.PyAudio()
    stream = p.open(format=format, channels=channels,
                    rate=rate, input=True,
                    frames_per_buffer=chunk)

    print("Listening... 🎤")
    time.sleep(1)

    frames = []
    for _ in range(0, int(rate / chunk * duration)):
        data = stream.read(chunk, exception_on_overflow=False)
        frames.append(data)

    stream.stop_stream()
    stream.close()
    p.terminate()

    wf = wave.open(filename, 'wb')
    wf.setnchannels(channels)
    wf.setsampwidth(p.get_sample_size(format))
    wf.setframerate(rate)
    wf.writeframes(b''.join(frames))
    wf.close()

def listen_command():
    record_audio()
    result = model.transcribe("temp.wav", language="en")

    text = result["text"].strip().lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)

    print("You said:", text)
    return text

# =========================
# 📁 APP INDEX
# =========================
def build_index():
    paths = ["C:\\Program Files", "C:\\Program Files (x86)"]

    apps = {}
    for base in paths:
        for root, dirs, files in os.walk(base):
            for file in files:
                if file.endswith(".exe"):
                    name = file.lower().replace(".exe", "")
                    apps[name] = os.path.join(root, file)

    with open("apps.json", "w") as f:
        json.dump(apps, f)

def load_index():
    if not os.path.exists("apps.json"):
        build_index()
    return json.load(open("apps.json"))

# =========================
# 🚀 OPEN
# =========================
def smart_open(app_name):
    apps = load_index()

    if app_name in apps:
        os.startfile(apps[app_name])
        return

    for key in apps:
        if app_name in key:
            os.startfile(apps[key])
            return

    pyautogui.press('win')
    time.sleep(1)
    pyautogui.write(app_name)
    pyautogui.press('enter')

# =========================
# 🎬 YOUTUBE
# =========================
last_results = []

def search_youtube(query):
    global last_results
    speak(f"Searching YouTube for {query}")
    results = VideosSearch(query, limit=5).result()['result']
    last_results = results

# =========================
# 🧠 CONTROL MODE
# =========================
control_mode = False

def control_actions(command):
    if "scroll down" in command:
        pyautogui.scroll(-500)

    elif "scroll up" in command:
        pyautogui.scroll(500)

    elif "click" in command:
        pyautogui.click()

    elif "type" in command:
        text = command.replace("type", "").strip()
        pyautogui.write(text)

    elif "enter" in command:
        pyautogui.press("enter")

    elif "back" in command:
        pyautogui.hotkey("alt", "left")

    elif "exit control" in command:
        global control_mode
        control_mode = False
        speak("Exiting control mode")

# =========================
# 🎯 COMMAND HANDLER
# =========================
def handle_command(command):
    global control_mode

    print("RAW:", command)

    # remove jarvis if present
    if "jarvis" in command:
        command = command.replace("jarvis", "").strip()

    # ===== CONTROL MODE =====
    if control_mode:
        control_actions(command)
        return True

    # ===== OPEN =====
    if "open" in command:
        app = command.replace("open", "").strip()
        speak(f"Opening {app}")
        smart_open(app)

        control_mode = True
        speak("Control mode activated")
        return True

    # ===== SEARCH =====
    if "search" in command:
        query = command.replace("search", "").strip()
        if "." in query: 
            if not query.startswith("http"): 
                query = "https://" + query
        webbrowser.open(f"https://www.google.com/search?q={query}")
        control_mode = True
        return True

    # ===== PLAY =====
    if "play" in command:
        query = command.replace("play", "").strip()
        search_youtube(query)
        return True

    # ===== SYSTEM =====
    if "shutdown" in command:
        os.system("shutdown /s /t 1")

    if "volume up" in command:
        pyautogui.press("volumeup")

    if "volume down" in command:
        pyautogui.press("volumedown")

    if "exit" in command:
        speak("Goodbye!")
        return False

    speak("I didn't understand")
    return True

# =========================
# 🧠 MAIN
# =========================
if __name__ == "__main__":
    speak("Assistant started")

    while True:
        cmd = listen_command()

        if cmd == "":
            continue

        if not handle_command(cmd):
            break