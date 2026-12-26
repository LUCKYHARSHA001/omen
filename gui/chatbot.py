import tkinter as tk
from tkinter import *
import ttkbootstrap as tb
from gui.styles import *
import threading
import time
import re

class OmenChatbotPanel(tk.Frame):
    def __init__(self, parent, get_case_data_callback, deep_search_trigger):
        super().__init__(parent, bg=OMEN_PANEL, bd=1, relief="solid")
        self.get_case_data = get_case_data_callback
        self.deep_search = deep_search_trigger
        self.is_open = False
        self.panel_width = 360
        self.current_x = 1500 
        self.setup_ui()

    def setup_ui(self):
        header = tk.Frame(self, bg=OMEN_PURPLE, pady=12)
        header.pack(fill=X, side=TOP)
        
        tk.Label(header, text="🔮 OMEN TACTICAL ARCHIVE AI", font=FONT_SUB, fg=OMEN_TEXT, bg=OMEN_PURPLE).pack(side=LEFT, padx=12)
        close_btn = tk.Button(header, text="×", font=("Helvetica", 14, "bold"), fg=OMEN_TEXT, bg=OMEN_PURPLE, bd=0, command=self.toggle_panel)
        close_btn.pack(side=RIGHT, padx=10)

        self.canvas = tk.Canvas(self, bg=OMEN_BG, bd=0, highlightthickness=0)
        self.scroll_frame = tk.Frame(self.canvas, bg=OMEN_BG)
        self.canvas.pack(side=TOP, fill=BOTH, expand=True, padx=5, pady=5)
        self.canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")

        input_frame = tb.Frame(self, bootstyle="dark", padding=10)
        input_frame.pack(fill=X, side=BOTTOM)
        
        self.entry = tk.Entry(input_frame, bg=OMEN_BG, fg=OMEN_GLOW, insertbackground=OMEN_GLOW, bd=1, font=FONT_TACTICAL)
        self.entry.pack(side=LEFT, fill=X, expand=True, padx=(0, 5), ipady=6)
        self.entry.bind("<Return>", lambda e: self.handle_send())
        
        send_btn = tk.Button(input_frame, text="SNIFF", font=FONT_TACTICAL, bg=OMEN_PURPLE, fg=OMEN_TEXT, bd=0, command=self.handle_send)
        send_btn.pack(side=RIGHT, ipady=4, ipadx=10)

        self.add_message("OMEN", "System online. Ask about 'total files', 'correlations', or request metadata/GPS (e.g., 'give gps for file 2', 'show 1st file metadata').")

    def toggle_panel(self):
        parent_width = self.master.winfo_width()
        target_x = (parent_width - self.panel_width) if not self.is_open else parent_width
        self.is_open = not self.is_open
        if self.is_open:
            self.lift()
            self.place(x=parent_width, rely=0.0, relheight=1.0, width=self.panel_width)
            self.current_x = parent_width
        self._animate_shadow_step(target_x)

    def _animate_shadow_step(self, target_x):
        diff = target_x - self.current_x
        if abs(diff) > 1:
            self.current_x += diff * 0.28
            self.place(x=int(self.current_x), rely=0.0, relheight=1.0, width=self.panel_width)
            self.master.after(15, lambda: self._animate_shadow_step(target_x))
        else:
            self.place(x=target_x, rely=0.0, relheight=1.0, width=self.panel_width)
            if not self.is_open: self.place_forget()

    def add_message(self, sender, text):
        is_omen = sender == "OMEN"
        lbl = tk.Label(self.scroll_frame, text=f"[{sender}]: {text}", font=FONT_TACTICAL, 
                       fg=OMEN_GLOW if is_omen else OMEN_TEXT, bg=OMEN_BG, justify=LEFT, anchor=W, wraplength=330)
        lbl.pack(fill=X, anchor=W, pady=6, padx=5)
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        self.canvas.yview_moveto(1.0)

    def handle_send(self):
        query = self.entry.get().strip()
        if not query: return
        self.add_message("AGENT", query)
        self.entry.delete(0, tk.END)
        threading.Thread(target=self.process_query, args=(query,), daemon=True).start()

    def process_query(self, query):
        time.sleep(0.1)
        records = self.get_case_data()
        q = query.lower().strip()
        
        # 1. SCOPE GUARDRAIL: Reject out-of-app / general knowledge queries 🛡️
        out_of_scope_keywords = ["ipl", "weather", "president", "movie", "recipe", "who is", "capital of", "cricket", "score"]
        if any(keyword in q for keyword in out_of_scope_keywords):
            res = "🛑 Out of Scope: I am dedicated strictly to OMEN digital forensic tasks and active scan results."
            self.master.after(0, lambda: self.add_message("OMEN", res))
            return

        # 2. FLEXIBLE FILE INDEX EXTRACTION (e.g., "1st file", "file 2", "#3", "4") 🔢
        file_idx = None
        num_match = re.search(r'(?:file|item|number|specimen|#)?\s*(\d+)(?:st|nd|rd|th)?', q)
        if num_match:
            file_idx = int(num_match.group(1)) - 1  # Converted to 0-based index

        # 3. INTENT DETECTION & COMMAND ROUTING 🧠

        # A. GPS / Location Queries
        if any(kw in q for kw in ["gps", "location", "coordinates", "where", "map", "place", "geo"]):
            if file_idx is not None:
                if 0 <= file_idx < len(records):
                    file_data = records[file_idx]
                    props = file_data.get("properties", [])
                    gps_props = [f"{k}: {v}" for k, v in props if any(x in k.lower() for x in ["gps", "location", "lat", "lon"])]
                    
                    if gps_props:
                        res = f"📍 Location Data for File #{file_idx+1}:\n" + "\n".join(gps_props)
                    else:
                        res = f"⚠️ File #{file_idx+1} contains no embedded EXIF GPS tags (stripped or unavailable)."
                else:
                    res = f"❌ File #{file_idx+1} is out of bounds. Active matrix context contains {len(records)} items."
            elif len(records) == 1:
                # Auto-default to single loaded file if no index specified
                props = records[0].get("properties", [])
                gps_props = [f"{k}: {v}" for k, v in props if any(x in k.lower() for x in ["gps", "location", "lat", "lon"])]
                if gps_props:
                    res = "📍 Location Data for loaded file:\n" + "\n".join(gps_props)
                else:
                    res = "⚠️ Loaded file contains no embedded EXIF GPS tags."
            else:
                res = "📍 Please specify a file number (e.g., 'give gps location for file 2' or 'where was 1st file taken?')."

        # B. Metadata / Property Inspection
        elif any(kw in q for kw in ["metadata", "exif", "details", "info", "show", "properties", "inspect"]):
            if file_idx is not None:
                if 0 <= file_idx < len(records):
                    self.master.after(0, lambda: self.deep_search(records[file_idx]))
                    res = f"🎯 Target located. STANDALONE FOCUS injected for File #{file_idx+1} under Metadata Module."
                else:
                    res = f"Boundary warning. Active matrix context contains only {len(records)} items."
            elif len(records) == 1:
                self.master.after(0, lambda: self.deep_search(records[0]))
                res = "🎯 Focus injected for active standalone file under Metadata Module."
            else:
                res = "To display a target standalone, specify a file number (e.g., 'show me 2nd file metadata')."

        # C. Total Files & Repository Summary
        elif any(kw in q for kw in ["total files", "how many files", "summary", "count", "overview", "total"]):
            res = f"📊 The current active session repository context has completely ingested and mapped {len(records)} standalone evidence files."

        # D. Correlation Sweeps
        elif any(kw in q for kw in ["correlated", "correlations", "links", "overlap", "intersect"]):
            dates, authors = {}, {}
            for f in records:
                for k, v in f.get("properties", []):
                    if "Timestamp" in k and re.match(r'^\d{4}', str(v)): 
                        dates[str(v)[:10]] = dates.get(str(v)[:10], 0) + 1
                    if "Author" in k and "Not Specified" not in str(v): 
                        authors[str(v)] = authors.get(str(v), 0) + 1
            
            d_links = sum(1 for d in dates.values() if d > 1)
            a_links = sum(1 for a in authors.values() if a > 1)
            res = f"Correlation analysis sweeps show: Found {d_links} overlapping creation dates and {a_links} intersecting media authors across specimens."

        # E. General OMEN Assistant Help
        elif any(kw in q for kw in ["help", "commands", "what can you do"]):
            res = (
                "🔮 OMEN AI Capabilities:\n"
                "• GPS / Location: 'give gps for file 2', 'where is 1st file'\n"
                "• Metadata Inspection: 'show 3rd file metadata', 'details for file 1'\n"
                "• Session Stats: 'total files', 'correlations'"
            )

        # F. App Fallback
        else:
            res = "Context captured. Ask me about 'total files', 'correlations', or request details/location for a file number."

        self.master.after(0, lambda: self.add_message("OMEN", res))