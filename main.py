# main.py
import os
import sys
import tkinter as tk
from tkinterdnd2 import TkinterDnD
from PIL import Image, ImageTk

from gui.dashboard import OmenDashboard
from gui.splash import OmenSplashScreen

def main():
    root = TkinterDnD.Tk()
    root.configure(bg="#050508")

    # Set application icon 🖼️
    possible_paths = [
        os.path.join("gui", "logo.png.jpeg"),
        os.path.join("gui", "logo.png"),
        os.path.join("gui", "logo.jpeg"),
        os.path.join("gui", "logo.jpg"),
    ]
    
    logo_path = None
    for path in possible_paths:
        if os.path.exists(path):
            logo_path = path
            break

    if logo_path:
        try:
            pil_img = Image.open(logo_path)
            app_icon = ImageTk.PhotoImage(pil_img)
            root.iconphoto(False, app_icon)
        except Exception as e:
            print(f"[!] Note: Could not set application icon: {e}")

    def launch_dashboard():
        for widget in root.winfo_children():
            widget.destroy()

        root.title("OMEN // PHANTOM WORKSTATION")
        root.geometry("1280x800")
        root.minsize(1024, 600)

        sw = root.winfo_screenwidth()
        sh = root.winfo_screenheight()
        x = int((sw - 1280) / 2)
        y = int((sh - 800) / 2)
        root.geometry(f"1280x800+{x}+{y}")

        app = OmenDashboard(root)

    OmenSplashScreen(root, launch_dashboard)
    root.mainloop()

if __name__ == "__main__":
    main()