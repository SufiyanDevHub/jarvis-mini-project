import pyttsx3
import speech_recognition as sr
import pyaudio
import webbrowser
import time
import pyautogui
r = sr.Recognizer()

def speak (text):
    engine = pyttsx3.init()
    engine.setProperty("rate",150)
    engine.say(text)
    engine.runAndWait()

while True:

    try:
        with sr.Microphone() as source:
            print("listening....")
            audio = r.listen(source)
        text = r.recognize_google(audio)
        print(text)
        text= text.lower()
        
        if "hello" in text:
            speak("Hello Sufiyaan")
            
        elif"your name"  in text:
            speak("I am Jaarvis, How can i help with you")
        elif "how are you" in text:
            speak("I am fine")
        elif "open youtube" in text:
            webbrowser.open("https://youtube.com")
        elif "play jo tum mere ho" in text:
            webbrowser.open("https://www.youtube.com/watch?v=ilNt2bikxDI&list=RDilNt2bikxDI&start_radio=1&pp=ygUNam90dW0gbWVyZSBob6AHAQ%3D%3D")
        elif "play perfect" in text:
            webbrowser.open("https://www.youtube.com/watch?v=cNGjD0VG4R8&list=RDcNGjD0VG4R8&start_radio=1&pp=ygUHcGVyZmVjdKAHAQ%3D%3D")
        elif "close youtube" in text:
            pyautogui.hotkey("ctrl",'w')
        elif "open facebook" in text:
            webbrowser.open("https://facebook.com")
        elif "close youtube" in text:
            pyautogui.hotkey("ctrl",'w')
        elif "open github" in text:
            webbrowser.open("https://github.com")
        elif "close youtube" in text:
            pyautogui.hotkey("ctrl",'w')
        elif "open linkedin" in text:
            webbrowser.open("https://linkedin.com")
        elif "close youtube" in text:
            pyautogui.hotkey("ctrl",'w')
        elif "open instagram" in text:
            webbrowser.open("https://instagram.com")
        elif "close youtube" in text:
            pyautogui.hotkey("ctrl",'w')
        elif "stop" in text:
            speak("Goodbye")
            break
        # time.sleep(2)
    except sr.UnknownValueError:
        print("Could not understand audio")

    except sr.RequestError:
        print("Check your internet connection")
    except Exception as e:
        print(e)