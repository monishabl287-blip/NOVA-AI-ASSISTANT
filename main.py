
import speech_recognition as sr
import pyttsx3
from datetime import datetime
import pyjokes

# Initialize NOVA voice
engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)

def speak(text):
    print("NOVA:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except sr.UnknownValueError:
        speak("Sorry, I did not understand.")
        return ""

    except sr.RequestError:
        speak("Please check your internet connection.")
        return ""

def run_nova():
    speak("Hello! I am NOVA, your personal AI assistant.")
    speak("How can I help you?")

    while True:
        command = listen()

        if "hello" in command:
            speak("Hello! Nice to meet you.")

        elif "time" in command:
            current_time = datetime.now().strftime("%I:%M %p")
            speak("The current time is " + current_time)

        elif "date" in command:
            today = datetime.now().strftime("%d %B %Y")
            speak("Today's date is " + today)

        elif "joke" in command:
            speak(pyjokes.get_joke())

        elif "your name" in command:
            speak("My name is NOVA.")

        elif "exit" in command or "stop" in command:
            speak("Goodbye! Have a nice day.")
            break

        elif command:
            speak("I am still learning. Please try another command.")

if __name__ == "__main__":
    run_nova()
