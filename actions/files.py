import os

def create_folder(name):
    path = os.path.join(os.path.expanduser("~"), "Desktop", name)
    os.makedirs(path, exist_ok=True)
