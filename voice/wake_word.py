"""
Wake Word Listener for WinVoice Agent
------------------------------------
PyInstaller-safe, low-CPU, cleanly stoppable wake word listener
"""

import os
import sys
import queue
import json
import threading
import sounddevice as sd

try:
    from vosk import Model, KaldiRecognizer
except ImportError:
    Model = None


# -----------------------------
# CONFIG
# -----------------------------

WAKE_WORD = "jarvis"

_audio_queue = queue.Queue()
_stop_event = threading.Event()


# -----------------------------
# PYINSTALLER RESOURCE HANDLING
# -----------------------------

def resource_path(relative_path):
    """
    Get absolute path to resource (works in dev & PyInstaller exe)
    """
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


# Path to Vosk model
MODEL_PATH = resource_path(os.path.join("models", "vosk"))


# Add native DLL path for Vosk (CRITICAL for Windows exe)
if hasattr(sys, "_MEIPASS"):
    vosk_dll_path = os.path.join(sys._MEIPASS, "vosk")
    if os.path.isdir(vosk_dll_path):
        os.add_dll_directory(vosk_dll_path)


# -----------------------------
# AUDIO CALLBACK
# -----------------------------

def _audio_callback(indata, frames, time, status):
    if not status:
        _audio_queue.put(bytes(indata))


def stop_wake_listener():
    _stop_event.set()


# -----------------------------
# WAKE WORD LISTENER
# -----------------------------

def wake_word_listener(on_wake):
    """
    Blocking wake word listener.
    Will gracefully disable if model/DLLs are unavailable.
    """

    if Model is None:
        print("⚠️ Wake word disabled (Vosk not installed)")
        return

    if not os.path.isdir(MODEL_PATH):
        print(f"⚠️ Wake word model not found: {MODEL_PATH}")
        return

    try:
        model = Model(MODEL_PATH)
    except Exception as e:
        print(f"⚠️ Wake word disabled (model load failed): {e}")
        return

    recognizer = KaldiRecognizer(model, 16000)
    print("👂 Wake word listener active")

    with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=_audio_callback,
    ):
        while not _stop_event.is_set():
            try:
                data = _audio_queue.get(timeout=0.2)  # non-blocking
            except queue.Empty:
                continue

            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "").lower()
                if WAKE_WORD in text:
                    on_wake()

    print("👋 Wake word listener stopped")
