"""
WinVoice Agent - Main Entry Point
--------------------------------
Local LLM (Ollama) + Wake Word + Tray + Settings UI
"""

import threading
import keyboard

from voice.listener import listen
from voice.wake_word import wake_word_listener, stop_wake_listener
from brain.parser import parse_command
from brain.llm_executor import llm_execute, warm_up_llm
from brain.dispatcher import dispatch
from utils.speaker import speak
from ui.tray import run_tray
from config.loader import load_config


# -----------------------------
# GLOBALS
# -----------------------------

shutdown_event = threading.Event()


# -----------------------------
# CLEAN SHUTDOWN (SIGNAL ONLY)
# -----------------------------

def shutdown():
    """
    Signals a clean shutdown of the agent.
    No sys.exit() here (tray-safe).
    """
    if shutdown_event.is_set():
        return

    print("👋 Shutting down WinVoice")
    speak("Shutting down WinVoice")

    shutdown_event.set()
    stop_wake_listener()
    keyboard.unhook_all()


# -----------------------------
# COMMAND HANDLER
# -----------------------------

def handle_command():
    if shutdown_event.is_set():
        return

    text = listen()
    if not text:
        return

    # -------------------------
    # VOICE EXIT
    # -------------------------
    if text in ["exit", "quit", "stop listening", "close agent"]:
        shutdown()
        return

    # -------------------------
    # RULE PARSER
    # -------------------------
    action, value = parse_command(text)

    # -------------------------
    # LOCAL LLM FALLBACK
    # -------------------------
    if action == "llm":
        action, value = llm_execute(text)
        if not action:
            speak("I did not understand that")
            return

    # -------------------------
    # DISPATCH ACTION
    # -------------------------
    result = dispatch(action, value)

    # -------------------------
    # SAFETY CONFIRMATIONS
    # -------------------------
    if result == "confirm_shutdown":
        confirm = listen()
        if confirm and "yes" in confirm:
            from actions.system import shutdown as system_shutdown
            system_shutdown()
        else:
            speak("Shutdown cancelled")

    elif result == "confirm_restart":
        confirm = listen()
        if confirm and "yes" in confirm:
            from actions.system import restart
            restart()
        else:
            speak("Restart cancelled")


# -----------------------------
# WAKE WORD CALLBACK
# -----------------------------

def on_wake_word():
    if shutdown_event.is_set():
        return

    speak("Yes?")
    handle_command()


# -----------------------------
# MAIN
# -----------------------------

def main():
    cfg = load_config()

    speak("WinVoice running in background")

    print("🎧 WinVoice running (system tray)")
    print("🎤 Say '{}' or press {} to speak".format(
        cfg.get("wake_word", "jarvis"),
        cfg.get("listen_hotkey", "ctrl+alt+v")
    ))
    print("❌ Press {} to exit".format(
        cfg.get("exit_hotkey", "ctrl+alt+q")
    ))

    # -------------------------
    # HOTKEYS
    # -------------------------
    keyboard.add_hotkey(
        cfg.get("listen_hotkey", "ctrl+alt+v"),
        handle_command
    )

    keyboard.add_hotkey(
        cfg.get("exit_hotkey", "ctrl+alt+q"),
        shutdown
    )

    # -------------------------
    # SYSTEM TRAY
    # -------------------------
    tray_thread = threading.Thread(
        target=run_tray,
        args=(handle_command, shutdown),
        daemon=True
    )
    tray_thread.start()

    # -------------------------
    # WAKE WORD (OPTIONAL)
    # -------------------------
    if cfg.get("wake_word_enabled", True):
        wake_thread = threading.Thread(
            target=wake_word_listener,
            args=(on_wake_word,),
            daemon=True
        )
        wake_thread.start()
        print("👂 Wake word listener active")

    # -------------------------
    # LOCAL LLM WARM-UP
    # -------------------------
    if cfg.get("use_local_llm", True):
        warm_up_llm()

    # -------------------------
    # IDLE UNTIL SHUTDOWN
    # -------------------------
    shutdown_event.wait()
    print("✅ WinVoice exited cleanly")


if __name__ == "__main__":
    main()
