"""
Local LLM Executor using Ollama (FINAL)
--------------------------------------
Offline, config-driven, hardened JSON parsing
"""

import json
import requests
from config.loader import load_config

OLLAMA_URL = "http://localhost:11434/api/generate"

SYSTEM_PROMPT = """
You are a Windows desktop automation agent.

You MUST reply with ONLY valid JSON.
Do NOT include explanations.
Do NOT include markdown.
Do NOT include extra text.
Do NOT include code blocks.

Allowed actions:
- open_app
- create_folder
- shutdown
- restart
- workflow
- unknown

JSON format (exact):
{"action":"<action>","value":"<value or null>"}

If you cannot map the command, reply with:
{"action":"unknown","value":null}
"""

def warm_up_llm():
    cfg = load_config()
    if not cfg.get("use_local_llm", True):
        return

    model = cfg.get("llm_model", "phi3:mini")
    try:
        requests.post(
            OLLAMA_URL,
            json={
                "model": model,
                "prompt": "Say OK",
                "stream": False
            },
            timeout=60
        )
        print("🔥 Local LLM warmed up")
    except Exception:
        print("⚠️ LLM warm-up skipped")

def llm_execute(text: str):
    cfg = load_config()
    if not cfg.get("use_local_llm", True):
        return None, None

    model = cfg.get("llm_model", "phi3:mini")

    payload = {
        "model": model,
        "prompt": f"{SYSTEM_PROMPT}\nUser command: {text}",
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=60)
        response.raise_for_status()

        raw = response.json().get("response", "").strip()

        # -------- Extract FIRST JSON object safely --------
        brace_stack = 0
        json_chars = []

        for ch in raw:
            if ch == "{":
                brace_stack += 1
            if brace_stack > 0:
                json_chars.append(ch)
            if ch == "}":
                brace_stack -= 1
                if brace_stack == 0:
                    break

        if not json_chars:
            raise ValueError("No JSON found in LLM output")

        data = json.loads("".join(json_chars))
        action = data.get("action")
        value = data.get("value")

        if action == "unknown":
            return None, None

        return action, value

    except Exception as e:
        print("⚠️ Local LLM failed:", e)
        return None, None
