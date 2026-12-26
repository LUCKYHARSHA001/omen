# gui/map_view.py
import tkinter as tk
from tkinter import messagebox
from tkintermapview import TkinterMapView
from gui.styles import OMEN_BG, OMEN_PANEL, OMEN_GLOW, OMEN_PURPLE, FONT_HEAVY, FONT_TACTICAL

class OmenGPSMapView(tk.Toplevel):
    def __init__(self, parent, case_db):
        super().__init__(parent)
        self.title("OMEN // GPS GEOLOCATION MATRIX MAP")
        self.geometry("900x650")
        self.configure(bg=OMEN_BG)
        self.case_db = case_db

        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"900x650+{int((sw-900)/2)}+{int((sh-650)/2)}")

        # Top Bar Header
        hdr = tk.Frame(self, bg=OMEN_PANEL, height=50)
        hdr.pack(fill="x", side="top")
        
        self.status_lbl = tk.Label(hdr, text="🗺️ SATELLITE & GPS TACTICAL GEOLOCATION MAP", font=FONT_HEAVY, fg=OMEN_GLOW, bg=OMEN_PANEL)
        self.status_lbl.pack(side="left", padx=15)

        # Embedded Map Widget
        self.map_widget = TkinterMapView(self, width=900, height=600, corner_radius=0)
        self.map_widget.pack(fill="both", expand=True)

        self.map_widget.set_tile_server("https://a.tile.openstreetmap.org/{z}/{x}/{y}.png")
