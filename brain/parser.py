"""
Command Parser for WinVoice Agent (STABLE CORE)
---------------------------------------------
No workflows. Rule-based + LLM fallback only.
"""

def parse_command(text: str):
    if not text:
        return None, None

    text = text.lower().strip()

    # Basic commands
    if text.startswith("open "):
        return "open_app", text.replace("open ", "").strip()

    if text.startswith("create folder "):
        return "create_folder", text.replace("create folder ", "").strip()

    if text in ["shutdown", "shut down", "power off"]:
        return "shutdown", None

    if text in ["restart", "reboot"]:
        return "restart", None

    # Everything else → LLM
    return "llm", text
