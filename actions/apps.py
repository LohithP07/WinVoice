"""
Application launcher for WinVoice Agent
Windows-safe, robust app launching
"""

import subprocess
import os
import shutil

# Known app paths (add more later)
APP_PATHS = {
    "chrome": [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ],
    "code": [
        r"C:\Program Files\Microsoft VS Code\Code.exe",
        r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    ],
    "spotify": [
    r"C:\Users\%USERNAME%\AppData\Roaming\Spotify\Spotify.exe",
    r"C:\Program Files\WindowsApps\SpotifyAB.SpotifyMusic_*\\Spotify.exe"
    ],
    "notepad": ["notepad.exe"],
    "explorer": ["explorer.exe"],
}


def open_app(app_name: str):
    """
    Opens an application safely on Windows.
    """
    app_name = app_name.replace(".exe", "").lower()

    # 1️⃣ If it's a system command (notepad, explorer)
    if shutil.which(app_name):
        subprocess.Popen(app_name)
        return

    # 2️⃣ Try known absolute paths
    paths = APP_PATHS.get(app_name, [])
    for path in paths:
        expanded = os.path.expandvars(path)
        if os.path.exists(expanded):
            subprocess.Popen(expanded)
            return

    # 3️⃣ Fallback: try shell execution
    try:
        subprocess.Popen(app_name, shell=True)
        return
    except Exception:
        pass

    raise FileNotFoundError(f"Could not find application: {app_name}")
