"""
Command Dispatcher for WinVoice Agent (STABLE CORE)
-------------------------------------------------
Executes simple actions only.
"""

from utils.speaker import speak
from actions.apps import open_app
from actions.files import create_folder
from actions.system import shutdown


def dispatch(action, value):
    if not action:
        return None

    if action == "open_app":
        speak(f"Opening {value}")
        open_app(value)
        return None

    if action == "create_folder":
        speak(f"Creating folder {value}")
        create_folder(value)
        return None

    if action == "shutdown":
        speak("Are you sure you want to shut down?")
        return "confirm_shutdown"

    if action == "restart":
        speak("Are you sure you want to restart?")
        return "confirm_restart"

    speak("I don't know how to do that")
    return None
