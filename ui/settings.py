"""
Settings UI for WinVoice Agent
------------------------------
Simple Tkinter-based configuration editor
"""

import tkinter as tk
from tkinter import ttk, messagebox
from config.loader import load_config, save_config


class SettingsWindow:
    def __init__(self):
        self.config = load_config()

        self.root = tk.Tk()
        self.root.title("WinVoice Settings")
        self.root.geometry("360x300")
        self.root.resizable(False, False)

        self._build_ui()

    def _build_ui(self):
        pad = {"padx": 10, "pady": 5}

        # Wake word enable
        self.wake_enabled = tk.BooleanVar(
            value=self.config.get("wake_word_enabled", True)
        )
        ttk.Checkbutton(
            self.root,
            text="Enable Wake Word",
            variable=self.wake_enabled
        ).pack(anchor="w", **pad)

        # Wake word text
        ttk.Label(self.root, text="Wake Word:").pack(anchor="w", **pad)
        self.wake_word = tk.StringVar(
            value=self.config.get("wake_word", "jarvis")
        )
        ttk.Entry(
            self.root,
            textvariable=self.wake_word
        ).pack(fill="x", **pad)

        ttk.Separator(self.root).pack(fill="x", pady=10)

        # Local LLM enable
        self.llm_enabled = tk.BooleanVar(
            value=self.config.get("use_local_llm", True)
        )
        ttk.Checkbutton(
            self.root,
            text="Use Local LLM (Ollama)",
            variable=self.llm_enabled
        ).pack(anchor="w", **pad)

        # LLM model
        ttk.Label(self.root, text="LLM Model:").pack(anchor="w", **pad)
        self.llm_model = tk.StringVar(
            value=self.config.get("llm_model", "phi3:mini")
        )
        ttk.Entry(
            self.root,
            textvariable=self.llm_model
        ).pack(fill="x", **pad)

        ttk.Separator(self.root).pack(fill="x", pady=10)

        # Buttons
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(fill="x", pady=15)

        ttk.Button(
            btn_frame,
            text="Save",
            command=self.save
        ).pack(side="left", expand=True, padx=10)

        ttk.Button(
            btn_frame,
            text="Cancel",
            command=self.root.destroy
        ).pack(side="right", expand=True, padx=10)

    def save(self):
        self.config["wake_word_enabled"] = self.wake_enabled.get()
        self.config["wake_word"] = self.wake_word.get().strip().lower()
        self.config["use_local_llm"] = self.llm_enabled.get()
        self.config["llm_model"] = self.llm_model.get().strip()

        save_config(self.config)
        messagebox.showinfo("WinVoice", "Settings saved successfully.")
        self.root.destroy()


def open_settings():
    SettingsWindow().root.mainloop()
