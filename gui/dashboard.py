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
        self.info_btn.pack(side=RIGHT, padx=5, pady=5)

        self.map_btn = tk.Button(top_btn_frame, text="🗺️ GPS MAP", font=FONT_TACTICAL, bg=OMEN_PANEL, fg=OMEN_GLOW, bd=1, relief="solid", activebackground=OMEN_PINK, activeforeground="#FFFFFF", command=self.open_map_view)
        self.map_btn.pack(side=RIGHT, padx=5, pady=5)

        self.export_pdf_btn = tk.Button(top_btn_frame, text="📄 EXPORT PDF", font=FONT_TACTICAL, bg=OMEN_PANEL, fg=OMEN_GLOW, bd=1, relief="solid", activebackground=OMEN_PINK, activeforeground="#FFFFFF", command=self.export_pdf)
        self.export_pdf_btn.pack(side=RIGHT, padx=5, pady=5)

        self.export_csv_btn = tk.Button(top_btn_frame, text="📊 EXPORT CSV", font=FONT_TACTICAL, bg=OMEN_PANEL, fg=OMEN_GLOW, bd=1, relief="solid", activebackground=OMEN_PINK, activeforeground="#FFFFFF", command=self.export_csv)
        self.export_csv_btn.pack(side=RIGHT, padx=5, pady=5)

        self.chat_btn = tk.Button(top_btn_frame, text="🌐 CYBER AI NET", font=FONT_TACTICAL, bg=OMEN_PINK, fg="#FFFFFF", bd=0, activebackground=OMEN_GLOW, activeforeground="#000000", command=self.toggle_chat)
        self.chat_btn.pack(side=RIGHT, padx=5, pady=5)

        workspace = tk.Frame(self, bg=OMEN_BG)
        workspace.pack(fill=BOTH, expand=True)

        # Left Animated Control Dock
        self.left_dock = tk.Frame(workspace, bg=OMEN_PANEL, width=240, bd=1, relief="solid")
        self.left_dock.pack(fill=Y, side=LEFT)
        self.left_dock.pack_propagate(False)

        # 📡 Live Animated Radar Canvas Sweeper!
        self.radar = CyberPulseRadar(self.left_dock)
        self.radar.pack(fill=X, pady=10)

        modes = [
            ("🌐 NET DASHBOARD", "Dashboard"),
            ("🔍 METADATA PROBES", "Metadata"),
            ("🔗 LINK CORRELATIONS", "Correlations"),
            ("⚙️ SYSTEM MATRIX", "Settings")
        ]
        for label, m_id in modes:
            btn = tk.Button(self.left_dock, text=label, font=FONT_TACTICAL, fg=OMEN_TEXT, bg=OMEN_PANEL, bd=0, anchor=W, padx=12, pady=10)
            btn.pack(fill=X)
            btn.bind("<Button-1>", lambda e, m=m_id: self.switch_tab_mode(m))
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=OMEN_GLOW, fg="#000000"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=OMEN_PANEL, fg=OMEN_TEXT))

        # Ingestion & Control Action Stack
        self.file_btn = tk.Button(self.left_dock, text="📄 INGEST MULTI FILES", font=FONT_TACTICAL, bg=OMEN_BG, fg=OMEN_GLOW, bd=1, relief="solid", command=self.select_files)
        self.file_btn.pack(fill=X, pady=(15, 2), padx=10, ipady=6)

        self.dir_btn = tk.Button(self.left_dock, text="📁 INGEST WHOLE FOLDER", font=FONT_TACTICAL, bg=OMEN_BG, fg=OMEN_GLOW, bd=1, relief="solid", command=self.select_folder)
        self.dir_btn.pack(fill=X, pady=2, padx=10, ipady=6)

        self.top_btn = tk.Button(self.left_dock, text="🔝 SCROLL TO TOP", font=FONT_TACTICAL, bg=OMEN_BG, fg=OMEN_GLOW, bd=1, relief="solid", command=self.scroll_to_top)
        self.top_btn.pack(fill=X, pady=2, padx=10, ipady=6)

        self.clear_btn = tk.Button(self.left_dock, text="🧹 FLUSH MATRIX DATA", font=FONT_TACTICAL, bg=OMEN_BG, fg=OMEN_GLOW, bd=1, relief="solid", command=self.clear_session_data)
        self.clear_btn.pack(fill=X, pady=2, padx=10, ipady=6)

        self.stop_btn = tk.Button(self.left_dock, text="🛑 ABORT SCAN SYSTEM", font=FONT_TACTICAL, bg=OMEN_BG, fg=OMEN_RISK, bd=1, relief="solid", command=self.abort_scan)
        self.stop_btn.pack(fill=X, pady=2, padx=10, ipady=6)

        self.lbl_status = tk.Label(self.left_dock, text="ACTIVE NODE: ONLINE\nNODES: 0", font=FONT_TACTICAL, fg=OMEN_SUCCESS, bg=OMEN_PANEL, pady=15)
        self.lbl_status.pack(side=BOTTOM, fill=X)

        # Right Workspace View Container
        self.right_container = tk.Frame(workspace, bg=OMEN_BG)
        self.right_container.pack(fill=BOTH, expand=True, side=LEFT, padx=10, pady=10)

        # View 1: Dashboard
        self.view_dashboard = tk.Frame(self.right_container, bg=OMEN_BG)
        self.dnd_hint = tk.Label(self.view_dashboard, text="📥 DRAG & DROP TARGETS INTO THE NEON MATRIX FOR SCANNING ⚡", font=FONT_TACTICAL, fg=OMEN_GLOW, bg=OMEN_PANEL, bd=1, relief="solid", pady=10)
        self.dnd_hint.pack(fill=X, pady=(0, 8))

        self.dash_list = tk.Text(self.view_dashboard, font=FONT_CYBER, bg=OMEN_PANEL, fg=OMEN_GLOW, bd=1, relief="solid", insertbackground=OMEN_GLOW)
        self.dash_list.pack(fill=BOTH, expand=True)

        # View 2: Metadata
        self.view_metadata = tk.Frame(self.right_container, bg=OMEN_BG)
        self.meta_dump = tk.Text(self.view_metadata, font=FONT_CYBER, bg=OMEN_PANEL, fg=OMEN_TEXT, bd=1, relief="solid", insertbackground=OMEN_GLOW)
        self.meta_dump.pack(fill=BOTH, expand=True)
