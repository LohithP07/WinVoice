"""
System Tray for WinVoice Agent
------------------------------
Tray control with clean shutdown (Windows-safe)
"""

import pystray
from PIL import Image, ImageDraw
from ui.settings import open_settings


def create_icon():
    """
    Create a simple tray icon
    """
    img = Image.new("RGB", (64, 64), "black")
    draw = ImageDraw.Draw(img)
    draw.ellipse((16, 16, 48, 48), fill="white")
    return img


def run_tray(on_listen, on_exit):
    """
    Starts the system tray icon

    Args:
        on_listen: function to trigger listening
        on_exit: function to signal shutdown
    """

    def handle_listen(icon, item):
        on_listen()

    def handle_exit(icon, item):
        icon.stop()   # Stop tray loop FIRST
        on_exit()     # Signal shutdown (NO sys.exit)

    menu = pystray.Menu(
    pystray.MenuItem("Listen (Ctrl+Alt+V)", handle_listen),
    pystray.MenuItem("Settings", lambda icon, item: open_settings()),
    pystray.MenuItem("Exit", handle_exit)
)


    icon = pystray.Icon(
        "WinVoice",
        create_icon(),
        "WinVoice Agent",
        menu
    )

    icon.run()
