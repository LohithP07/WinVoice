# 🎙️ WinVoice

**WinVoice** is a lightweight, offline-first Windows voice assistant that runs quietly in the system tray and lets you control your PC using voice commands.

It is designed to be simple, fast, privacy-friendly, and extensible — without relying on cloud APIs.

---

## ✨ Features

- 🎧 Push-to-talk voice commands  
- 👂 Optional wake word support  
- 🧠 Local LLM integration via **Ollama** (no API keys required)  
- 🖥️ Windows automation (open apps, create folders, system actions)  
- ⚙️ Simple Settings UI (tray-based)  
- 📦 Packaged as a single Windows `.exe`  
- 📴 Works fully offline (except for initial model downloads)  

---

## 🖥️ Supported Platform

- **Windows 10 / Windows 11**
- Python **3.10+** (only required for development)

---

## 🚀 Quick Start (Recommended – EXE)

1. Download the latest **WinVoice.exe** from the  
   👉 **Releases** section of this repository

2. Install **Ollama**  
   https://ollama.com

3. Pull a local model (recommended):

   ```bash
   ollama pull phi3:mini
   ```

4. Run `WinVoice.exe`

5. Access settings from the **system tray icon**

---

## 🎙️ Usage

### Default Controls
- **Push to Talk:** `Ctrl + Alt + V`
- **Exit:** `Ctrl + Alt + Q`
- **Wake Word:** `jarvis` (configurable)

### Example Voice Commands
- “Open Chrome”
- “Open Spotify”
- “Create folder test”
- “Shutdown”
- “Restart”

More natural or conversational commands are handled by the **local LLM** when enabled.

---

## ⚙️ Configuration

Settings are stored in:

```
config/config.json
```

You can configure:
- Enable / disable wake word
- Wake word text
- Enable / disable local LLM
- LLM model name
- Hotkeys

A **Settings UI** is available via the system tray for easy changes.

---

## 🧠 Local LLM (Offline AI)

WinVoice integrates with **Ollama** for local AI reasoning.

- No cloud APIs  
- No API keys  
- Models run locally  
- Loaded only when needed  

Recommended model:

```bash
phi3:mini
```

Other Ollama-supported models may also work.

---

## 🧑‍💻 Development Setup

For developers or contributors:

```bash
git clone https://github.com/LohithP07/WinVoice.git
cd WinVoice
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

---

## 📦 Building the EXE (Advanced)

```bash
pyinstaller --onefile --noconsole run_agent.py
```

> ⚠️ Large models (Vosk, LLMs) are **not included** in the repository.

---

## 📁 Project Structure (Overview)

```
winvoice/
├── actions/        # System actions (apps, files, system)
├── brain/          # Parsing and LLM logic
├── config/         # Configuration and loader
├── ui/             # Tray and settings UI
├── utils/          # Helpers (speech, logging, etc.)
├── voice/          # Voice input and wake word
├── main.py         # Main entry point
├── run_agent.py    # EXE entry point
└── requirements.txt
```

---

## 🛣️ Roadmap

Planned improvements:
- Workflow editor
- Startup on Windows boot
- Improved wake word accuracy
- App alias editor
- Installer (`.msi`)
- Plugin / extension system

---

## 🧠 Design Philosophy

WinVoice aims to be:
- Offline-first
- Transparent
- Minimal
- Hackable
- Low-resource

It is built as a learning-friendly but production-minded project.

---

## 📄 License

MIT License  
You are free to use, modify, and distribute this project.

---

## 🙌 Author

Built by **Lohith Padavala**  
GitHub: https://github.com/LohithP07
