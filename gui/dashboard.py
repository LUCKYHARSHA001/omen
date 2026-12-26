import os
import tkinter as tk
from tkinter import filedialog, messagebox, BOTH, X, Y, TOP, LEFT, RIGHT, BOTTOM, W, END, NORMAL, DISABLED, CENTER
import ttkbootstrap as tb
from gui.styles import *
from gui.cyber_anim import DynamicNetworkMesh, TacticalSonarScanner, CyberPulseRadar, ActivityWaveform, NeonGlitchHeader
from gui.chatbot import OmenChatbotPanel
from gui.map_view import OmenGPSMapView
from reports.report_generator import ForensicReportGenerator
from scanner.folder_scanner import ShroudedScanner
import threading
import re
from PIL import Image, ImageTk
from tkinterdnd2 import DND_FILES

class OmenDashboard(tk.Frame):
    def __init__(self, root):
        super().__init__(root, bg=OMEN_BG)
        self.root = root
        self.pack(fill=BOTH, expand=True)
        
        self.scan_state = {"stop_requested": False}
        self.loaded_cases_db = []
        self.current_mode = "Dashboard"
        self.corr_filter = "Date"
        
        self.style_manager = tb.Style(theme="darkly")
        
        self.logo_image = None
        self.load_logo()
        
        self.setup_ui()
        self.setup_drag_and_drop()

    def load_logo(self):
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
                pil_img = pil_img.resize((40, 40), Image.Resampling.LANCZOS)
                self.logo_image = ImageTk.PhotoImage(pil_img)
            except Exception as e:
                print(f"[!] Warning: Could not load logo image at {logo_path}: {e}")
        else:
            print("[!] Logo image file not found in gui/ directory.")

    def setup_ui(self):
        self.root.configure(bg=OMEN_BG)

        # ⚡ Live Animated Header Bar
        self.top_bar = NeonGlitchHeader(self)
        self.top_bar.pack(fill=X, side=TOP)

        # Top Action Panel
        top_btn_frame = tk.Frame(self, bg=OMEN_PANEL, height=45, bd=1, relief="solid")
        top_btn_frame.pack(fill=X, side=TOP)

        if self.logo_image:
            self.logo_label = tk.Label(top_btn_frame, image=self.logo_image, bg=OMEN_PANEL)
            self.logo_label.pack(side=LEFT, padx=10)

        self.info_btn = tk.Button(top_btn_frame, text="ℹ️ SYSTEM INFO", font=FONT_TACTICAL, bg=OMEN_PANEL, fg=OMEN_GLOW, bd=1, relief="solid", activebackground=OMEN_PINK, activeforeground="#FFFFFF", command=self.open_info_dialog)
