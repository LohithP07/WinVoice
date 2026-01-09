import tkinter as tk

def start_ui():
    root = tk.Tk()
    root.title("WinVoice Agent")
    root.geometry("300x200")

    tk.Label(root, text="WinVoice Running").pack(pady=20)
    tk.Button(root, text="Exit", command=root.quit).pack()

    root.mainloop()
