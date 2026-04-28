# import os
# import json
# import pyautogui
# import time

# import speech_recognition as sr
# import pyttsx3

# # 🔊 text → speech
# engine = pyttsx3.init()

# def speak(text):
#     print("Assistant:", text)
#     engine.say(text)
#     engine.runAndWait()


# # 🎤 speech → text
# def listen_command():
#     recognizer = sr.Recognizer()

#     with sr.Microphone() as source:
#         print("Listening... 🎤")
#         recognizer.adjust_for_ambient_noise(source)
#         audio = recognizer.listen(source)

#     try:
#         command = recognizer.recognize_google(audio)
#         print("You said:", command)
#         return command.lower()
#     except:
#         print("Could not understand")
#         return ""

# # =========================
# # 🔹 STEP 1: BUILD INDEX
# # =========================
# def build_index():
#     paths = [
#         "C:\\Program Files",
#         "C:\\Program Files (x86)",
#         os.path.expanduser("~\\AppData\\Local"),
#         os.path.expanduser("~\\AppData\\Roaming")
#     ]

#     apps = {}

#     for base in paths:
#         for root, dirs, files in os.walk(base):
#             for file in files:
#                 if file.endswith(".exe"):
#                     name = file.lower().replace(".exe", "")
#                     full_path = os.path.join(root, file)

#                     if name not in apps:
#                         apps[name] = full_path

#     with open("apps.json", "w") as f:
#         json.dump(apps, f, indent=2)

#     print("✅ App index created")


# # =========================
# # 🔹 STEP 2: LOAD INDEX
# # =========================
# def load_index():
#     if not os.path.exists("apps.json"):
#         build_index()

#     with open("apps.json", "r") as f:
#         return json.load(f)


# # =========================
# # 🔹 STEP 3: WINDOWS SEARCH
# # =========================
# def open_with_windows_search(app_name):
#     print(f"[Fallback] Opening {app_name} via Windows search...")

#     pyautogui.press('win')
#     time.sleep(0.5)

#     pyautogui.write(app_name, interval=0.05)
#     time.sleep(0.5)

#     pyautogui.press('enter')


# # =========================
# # 🔹 STEP 4: PROGRAM FILES SEARCH
# # =========================
# def search_in_program_files(app_name):
#     paths = [
#         "C:\\Program Files",
#         "C:\\Program Files (x86)"
#     ]

#     for base in paths:
#         for root, dirs, files in os.walk(base):
#             for file in files:
#                 if file.lower().endswith(".exe") and app_name in file.lower():
#                     full_path = os.path.join(root, file)
#                     print(f"[Path Found] Opening: {full_path}")
#                     os.startfile(full_path)
#                     return True
#     return False


# # =========================
# # 🔹 STEP 5: SMART MATCHING
# # =========================
# def find_best_match(app_name, apps):
#     app_name = app_name.lower()

#     best_match = None
#     best_score = 0

#     for key in apps:
#         key_lower = key.lower()

#         # exact match
#         if app_name == key_lower:
#             return key

#         # partial scoring
#         if app_name in key_lower:
#             score = len(app_name) / len(key_lower)
#         elif key_lower in app_name:
#             score = len(key_lower) / len(app_name)
#         else:
#             continue

#         if score > best_score:
#             best_score = score
#             best_match = key

#     return best_match


# # =========================
# # 🔹 STEP 6: SMART OPEN
# # =========================
# def smart_open(app_name):
#     apps = load_index()
#     app_name = app_name.lower()

#     print(f"\n🚀 Opening {app_name}...")

#     # ✅ Step 1: Direct
#     try:
#         os.startfile(app_name)
#         return
#     except:
#         pass

#     # ✅ Step 2: Variations
#     variants = [
#         app_name,
#         app_name.replace(" ", ""),
#         app_name.replace(" ", "_"),
#         app_name.replace(" ", "-")
#     ]

#     for name in variants:
#         try:
#             os.startfile(name)
#             return
#         except:
#             continue

#     # ✅ Step 3: Exact index lookup
#     if app_name in apps:
#         print(f"[Index] Opening: {apps[app_name]}")
#         os.startfile(apps[app_name])
#         return

#     # ✅ Step 4: Smart best match 🔥
#     match = find_best_match(app_name, apps)
#     if match:
#         print(f"[Best Match: {match}] Opening: {apps[match]}")
#         os.startfile(apps[match])
#         return

#     # ✅ Step 5: Program Files fallback
#     if search_in_program_files(app_name):
#         return

#     # ❌ Step 6: Final fallback
#     open_with_windows_search(app_name)


# # =========================
# # 🔹 TEST
# # =========================

# def handle_command(command):
    
#     # 🔹 OPEN APPS
#     if "open" in command:
#         app = command.replace("open", "").strip()
#         speak(f"Opening {app}")
#         smart_open(app)

#     # 🔹 TIME
#     elif "time" in command:
#         import datetime
#         current_time = datetime.datetime.now().strftime("%H:%M")
#         speak(f"The time is {current_time}")

#     # 🔹 SEARCH GOOGLE
#     elif "search" in command:
#         import webbrowser
#         query = command.replace("search", "").strip()
#         speak(f"Searching for {query}")
#         # ✅ If user says .com → direct open
#         if ".com" in query:
#             speak(f"Opening {query}")
#             webbrowser.open(f"https://{query}")
        
#         else:
#             # 🔍 Otherwise → search
#             speak(f"Searching for {query}")
#             webbrowser.open(f"https://www.google.com/search?q={query}")

#     # 🔹 PLAY ON YOUTUBE
#     elif "play" in command:
#         import webbrowser
#         query = command.replace("play", "").strip()
#         speak(f"Playing {query} on YouTube")
#         webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        

#     # 🔹 SYSTEM CONTROL
#     elif "shutdown" in command:
#         speak("Shutting down system")
#         os.system("shutdown /s /t 5")

#     elif "restart" in command:
#         speak("Restarting system")
#         os.system("shutdown /r /t 5")

#     # 🔹 EXIT
#     elif "exit" in command or "stop" in command:
#         speak("Goodbye!")
#         return False

#     # 🔹 DEFAULT
#     else:
#         speak("I didn't understand")

#     return True



# if __name__ == "__main__":
#     while True:
#         command = listen_command()

#         if command == "":
#             continue

#         if not handle_command(command):
#             break

