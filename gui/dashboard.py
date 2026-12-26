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
        self.meta_dump.tag_config("header", foreground=OMEN_GLOW)

        self.deep_frame = tk.LabelFrame(self.view_metadata, text=" ⚡ CYBER TARGET SINGLE PROBE CHANNEL ⚡ ", font=FONT_TACTICAL, fg=OMEN_GLOW, bg=OMEN_PANEL, bd=1, relief="solid", height=130)
        self.deep_frame.pack(fill=X, side=BOTTOM, pady=(10, 0))
        self.deep_frame.pack_propagate(False)
        self.deep_text = tk.Text(self.deep_frame, bg=OMEN_BG, fg=OMEN_GLOW, font=FONT_CYBER, bd=0)
        self.deep_text.pack(fill=BOTH, expand=True, padx=8, pady=8)

        # View 3: Correlations
        self.view_correlations = tk.Frame(self.right_container, bg=OMEN_BG)
        filter_row = tk.Frame(self.view_correlations, bg=OMEN_BG)
        filter_row.pack(fill=X, side=TOP, pady=(0, 10))
        
        tk.Label(filter_row, text="CROSS-MATCH BY:", font=FONT_TACTICAL, fg=OMEN_TEXT, bg=OMEN_BG).pack(side=LEFT, padx=(0, 10))
        for filter_label, f_id in [("📅 DATE MATCHES", "Date"), ("👤 AUTHOR / ARTIST", "Author"), ("📁 SHARED FOLDERS", "Dir")]:
            btn = tk.Button(filter_row, text=filter_label, font=FONT_TACTICAL, bg=OMEN_PANEL, fg=OMEN_GLOW, bd=1, relief="solid", padx=8, pady=4, activebackground=OMEN_PINK)
            btn.pack(side=LEFT, padx=5)
            btn.bind("<Button-1>", lambda e, f=f_id: self.change_correlation_filter(f))

        self.corr_txt = tk.Text(self.view_correlations, font=FONT_CYBER, bg=OMEN_PANEL, fg=OMEN_GLOW, bd=1, relief="solid", insertbackground=OMEN_GLOW)
        self.corr_txt.pack(fill=BOTH, expand=True)

        # View 4: Settings
        self.view_settings = tk.Frame(self.right_container, bg=OMEN_BG)
        self.setting_frame = tb.LabelFrame(self.view_settings, text=" CYBER CORE CONFIGURATION ⚙️ ", bootstyle="dark", padding=20)
        self.setting_frame.pack(fill=BOTH, expand=True)
        tk.Label(self.setting_frame, text="⚡ OMEN CYBER NET ENGINE IS LOCKED TO MAXIMUM PERFORMANCE MODE ⚡", font=FONT_TACTICAL, fg=OMEN_GLOW, bg=OMEN_PANEL).pack(anchor=W, pady=15)

        # Bottom System Log Monitor
        self.log_frame = tk.LabelFrame(self.right_container, text=" RECENT FORENSIC TRACE ENGINE LOGS 📜 ", font=FONT_TACTICAL, fg=OMEN_GLOW, bg=OMEN_PANEL, bd=1, relief="solid", height=120)
        self.log_frame.pack(fill=X, side=BOTTOM, pady=(10, 0))
        self.log_frame.pack_propagate(False)
        self.log_text = tk.Text(self.log_frame, bg=OMEN_BG, fg=OMEN_SUBTEXT, font=("Courier New", 9), bd=0, state=DISABLED)
        self.log_text.pack(fill=BOTH, expand=True, padx=8, pady=8)

        self.chatbot = OmenChatbotPanel(self, self.get_table_rows, self.trigger_deep_search_display)
        self.show_intended_view()

    def scroll_to_top(self):
        self.dash_list.see("1.0")
        self.meta_dump.see("1.0")
        self.corr_txt.see("1.0")

    def open_map_view(self):
        if not self.loaded_cases_db:
            messagebox.showwarning("OMEN GPS Map 🗺️", "No evidence files ingested yet!")
            return
        OmenGPSMapView(self.root, self.loaded_cases_db)

    def export_pdf(self):
        if not self.loaded_cases_db:
            messagebox.showwarning("OMEN PDF Generator 📄", "No evidence matrix available to export.")
            return
        out = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Document", "*.pdf")], title="Save Forensic PDF Report")
        if out:
            success, msg = ForensicReportGenerator.generate_pdf_report(self.loaded_cases_db, out)
            if success: messagebox.showinfo("OMEN Report Engine 🌟", msg)
            else: messagebox.showerror("OMEN Report Engine ❌", f"Failed: {msg}")

    def export_csv(self):
        if not self.loaded_cases_db:
            messagebox.showwarning("OMEN CSV Generator 📊", "No evidence matrix available to export.")
            return
        out = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Matrix File", "*.csv")], title="Save CSV Evidence Dump")
        if out:
            success, msg = ForensicReportGenerator.export_csv(self.loaded_cases_db, out)
            if success: messagebox.showinfo("OMEN Matrix Engine 🌟", msg)
            else: messagebox.showerror("OMEN Matrix Engine ❌", f"Failed: {msg}")

    def setup_drag_and_drop(self):
        try:
            self.root.drop_target_register(DND_FILES)
            self.root.dnd_bind('<<Drop>>', self.handle_dropped_files)
        except Exception as e:
            self.write_to_log(f"[!] Drag & drop registration notice: {e}")

    def handle_dropped_files(self, event):
        raw_paths = self.root.tk.splitlist(event.data)
        if raw_paths:
            self.write_to_log(f"[+] Dropped target batch received: {len(raw_paths)} items. 📥")
            self.start_scan_thread(raw_paths)

    def select_files(self):
        f_types = [("All Files", "*.*"), ("Media / Docs Targets", "*.jpg *.jpeg *.png *.pdf *.docx *.mp3 *.mp4")]
        targets = filedialog.askopenfilenames(title="Ingest Evidence Targets Matrix", filetypes=f_types)
        if targets:
            self.start_scan_thread(targets)

    def select_folder(self):
        target_dir = filedialog.askdirectory(title="Select Root Evidence Directory")
        if target_dir:
            self.start_scan_thread([target_dir])

    def start_scan_thread(self, targets):
        self.scan_state["stop_requested"] = False
        scanner = ShroudedScanner(self.safe_process_incoming_payload, self.scan_finished, self.scan_state)
        threading.Thread(target=scanner.scan_target, args=(targets,), daemon=True).start()

    def safe_process_incoming_payload(self, metadata, current, total):
        self.root.after(0, lambda: self.process_incoming_payload(metadata, current, total))

    def process_incoming_payload(self, metadata, current, total):
        self.loaded_cases_db.append(metadata)
        
        self.dash_list.insert(END, f"[{len(self.loaded_cases_db):03d}] Node: {metadata['name']}\n      ↳ Path: {metadata['dir']}\n\n")
        self.dash_list.see(END)

        self.meta_dump.insert(END, f"📁 FILE NODE [{len(self.loaded_cases_db):02d}]: {metadata['name'].upper()}\n", "header")
        for k, v in metadata["properties"]:
            self.meta_dump.insert(END, f"   -> {k:<38}: {v}\n")
        self.meta_dump.insert(END, "\n" + "-"*80 + "\n\n")
        self.meta_dump.see(END)

        self.write_to_log(f"[!] Ingested: {metadata['name']} ⚡")
        self.lbl_status.config(text=f"ACTIVE NODE:\n{self.current_mode.upper()}\n\nNODES: {len(self.loaded_cases_db)}")

    def open_info_dialog(self):
        info_win = tk.Toplevel(self.root)
        info_win.title("OMEN // SYSTEM INFORMATION & BLUEPRINT ℹ️")
        info_win.geometry("800x650")
        info_win.configure(bg=OMEN_BG)
        info_win.transient(self.root)
        info_win.grab_set()

        sw = info_win.winfo_screenwidth()
        sh = info_win.winfo_screenheight()
        info_win.geometry(f"800x650+{int((sw-800)/2)}+{int((sh-650)/2)}")

        lbl_header = tk.Label(info_win, text="⚡ OMEN CYBER NET SUITE ⚡", font=FONT_HEAVY, fg=OMEN_GLOW, bg=OMEN_BG, pady=10)
        lbl_header.pack(fill=X)

        info_text = tk.Text(info_win, bg=OMEN_PANEL, fg=OMEN_TEXT, font=("Courier New", 9), bd=1, relief="solid", padx=15, pady=15, wrap="word")
        info_text.pack(fill=BOTH, expand=True, padx=20, pady=(0, 15))

        details = """========================================================================
                      SYSTEM MANIFEST & OPERATIONAL GUIDE 🚀
========================================================================

📌 WHAT IS THIS APP?
------------------------------------------------------------------------
OMEN Cyber Net Suite is an advanced, lightweight Python-based 
Digital Forensics & Incident Response (DFIR) artifact analyzer. It combines 
multithreaded file parsing, EXIF data extraction, cryptographic hashing, 
and automated correlation mapping into a unified tactical dashboard.

🚀 KEY FEATURES & CAPABILITIES
------------------------------------------------------------------------
1. Multi-Target Ingestion:
   - Drag & drop or batch select individual files or entire directory trees.
   - Multithreaded background worker prevents UI freezing during massive scans.

2. Comprehensive Metadata Extraction:
   - Media (JPEG, PNG, MP4, MP3): Camera make/model, ISO, GPS tags, timestamps.
   - Documents (PDF, DOCX): Author, creation/modification dates, page counts.
   - System Artifacts: SHA-256 / MD5 hashing, file permissions, structural attributes.

3. Interactive Correlation Engine:
   - Link cross-case specimens by overlapping timestamp vectors, author signatures, 
     or directory origins to identify hidden connections.

4. GPS Mapping & Visual Tracking:
   - Automatically plots extracted geotags on interactive map overlays using OpenStreetMap.

5. Tactical AI Assistant (Cyber AI Net):
   - Integrated offline/local query engine to search through ingested evidence, 
     summarize findings, and isolate key targets automatically.

6. Evidence Export Engine:
   - Export structured forensic case notes directly into professional PDF reports 
     or raw CSV data matrices for court presentation or further processing.

========================================================================
                        DEVELOPER CREDENTIALS
========================================================================
👨‍💻 DEVELOPER NAME : M.Mahendra Dhoni
🆔 EMPLOYEE / ST ID: ST#IS#9771
========================================================================"""

        info_text.insert(END, details)
        info_text.config(state=DISABLED)

        close_btn = tk.Button(info_win, text="CLOSE MATRIX MANIFEST ❌", font=FONT_TACTICAL, bg=OMEN_PINK, fg="#FFFFFF", bd=0, command=info_win.destroy)
        close_btn.pack(pady=(0, 15), ipady=6, ipadx=20)

    def change_correlation_filter(self, chosen_filter):
        self.corr_filter = chosen_filter
        self.run_correlations_logic()

    def show_intended_view(self):
        self.view_dashboard.pack_forget()
        self.view_metadata.pack_forget()
        self.view_correlations.pack_forget()
        self.view_settings.pack_forget()

        if self.current_mode == "Dashboard": self.view_dashboard.pack(fill=BOTH, expand=True)
        elif self.current_mode == "Metadata": self.view_metadata.pack(fill=BOTH, expand=True)
        elif self.current_mode == "Correlations": self.view_correlations.pack(fill=BOTH, expand=True); self.run_correlations_logic()
        elif self.current_mode == "Settings": self.view_settings.pack(fill=BOTH, expand=True)
        
        self.lbl_status.config(text=f"ACTIVE NODE:\n{self.current_mode.upper()}\n\nNODES: {len(self.loaded_cases_db)}")

    def switch_tab_mode(self, target_mode):
        self.current_mode = target_mode
        self.show_intended_view()

    def run_correlations_logic(self):
        self.corr_txt.delete("1.0", END)
        tracker = {}

        self.corr_txt.insert(END, f"[+] ACTIVE CORRELATION SCOPE FILTER: BY {self.corr_filter.upper()} 🔗\n\n")

        for f in self.loaded_cases_db:
            file_name = f.get("name", "Unknown Specimen")
            for k, v in f.get("properties", []):
                k_str = str(k).strip()
                k_lower = k_str.lower()
                v_str = str(v).strip()

                if not v_str or "unspecified" in v_str.lower():
                    continue

                if self.corr_filter == "Date":
                    if any(term in k_lower for term in ["date", "time", "created", "modified", "timestamp", "change", "access"]):
                        match_iso = re.search(r'(\d{4})[-:/](\d{2})[-:/](\d{2})', v_str)
                        match_dmy = re.search(r'(\d{2})[-:/](\d{2})[-:/](\d{4})', v_str)
                        
                        date_key = None
                        if match_iso:
                            date_key = f"{match_iso.group(1)}-{match_iso.group(2)}-{match_iso.group(3)}"
                        elif match_dmy:
                            date_key = f"{match_dmy.group(3)}-{match_dmy.group(2)}-{match_dmy.group(1)}"
                            
                        if date_key:
                            if date_key not in tracker:
                                tracker[date_key] = set()
                            tracker[date_key].add((file_name, k_str))

                elif self.corr_filter == "Author":
                    if any(term in k_lower for term in ["author", "artist", "creator", "owner", "user", "xpauthor"]):
                        tokens = [t.strip() for t in v_str.split(",") if t.strip() and "unspecified" not in t.lower()]
                        for token in tokens:
                            if token not in tracker:
                                tracker[token] = set()
                            tracker[token].add((file_name, k_str))

                elif self.corr_filter == "Dir":
                    if any(term in k_lower for term in ["directory", "dir", "path", "folder"]):
                        if v_str not in tracker:
                            tracker[v_str] = set()
                        tracker[v_str].add((file_name, k_str))

        found = False
        for key, linked_items in tracker.items():
            if len(linked_items) > 1:
                total_count = len(linked_items)
                self.corr_txt.insert(END, f"🚨 [MATCH ATTR - {self.corr_filter.upper()}]: Overlapping Signature Vector Found [{key}] ({total_count} Tag Matches) 📊\n")
                
                sorted_items = sorted(list(linked_items), key=lambda x: x[0])
                for idx, (fn, tag_name) in enumerate(sorted_items, 1):
                    self.corr_txt.insert(END, f"   [{idx:02d}/{total_count:02d}] Node: {fn}  ---> [Tag: {tag_name}]\n")
                    
                self.corr_txt.insert(END, "\n")
                found = True
                
        if not found: 
            self.corr_txt.insert(END, f"[+] Analysis sweep clear. Zero matching crossing connections found by {self.corr_filter}. ✨\n")

    def trigger_deep_search_display(self, file_meta_struct):
        if self.current_mode != "Metadata": self.switch_tab_mode("Metadata")
        self.deep_text.config(state=NORMAL)
        self.deep_text.delete("1.0", END)
        self.deep_text.insert(END, f"🎯 ISOLATED TRACE FOCUS SPECIMEN MAP: {file_meta_struct['name'].upper()} ⚡\n")
        self.deep_text.insert(END, "="*60 + "\n")
        for k, v in file_meta_struct["properties"]:
            self.deep_text.insert(END, f" -> {k:<38}: {v}\n")

    def clear_session_data(self):
        self.loaded_cases_db.clear()
        self.dash_list.delete("1.0", END)
        self.meta_dump.delete("1.0", END)
        self.corr_txt.delete("1.0", END)
        self.deep_text.delete("1.0", END)
        self.write_to_log("[-] [FLUSH] Session matrix databases cleared safely. 🧹")
        self.show_intended_view()
        messagebox.showinfo("OMEN Engine 🧹", "Active specimen matrix successfully cleared.")

    def write_to_log(self, message):
        self.log_text.config(state=NORMAL)
        self.log_text.insert(END, f"{message}\n")
        self.log_text.see(END)
        self.log_text.config(state=DISABLED)

    def scan_finished(self, aborted=False): 
        self.root.after(0, lambda: self.write_to_log("[+] Matrix ingestion scan completed successfully. 🎉"))
        
    def abort_scan(self): self.scan_state["stop_requested"] = True
    def toggle_chat(self): self.chatbot.toggle_panel()
    def get_table_rows(self): return self.loaded_cases_db