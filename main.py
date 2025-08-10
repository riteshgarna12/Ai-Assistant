import os
import warnings
import eel
from backend.auth import recoganize
from backend.auth.recoganize import AuthenticateFace
from backend.feature import *
from backend.command import *

# Suppress only specific UserWarnings from pkg_resources
warnings.filterwarnings("ignore", category=UserWarning, module="pkg_resources")

def start():
    eel.init("frontend") 
    play_assistant_sound()

    @eel.expose
    def init():
        eel.hideLoader()
        speak("Welcome to Jarvis")
        speak("Ready for Face Authentication")
        flag = recoganize.AuthenticateFace()
        if flag == 1:
            speak("Face recognized successfully")
            eel.hideFaceAuth()
            eel.hideFaceAuthSuccess()
            speak("Welcome to Your Assistant")
            eel.hideStart()
            play_assistant_sound()
        else:
            speak("Face not recognized. Please try again")

        return "Face Authentication Process Completed"

    os.system('start msedge.exe --app="http://127.0.0.1:8000/index.html"')
    eel.start("index.html", mode=None, host="localhost", block=True)

# Run the assistant
if __name__ == "__main__":
    start()
