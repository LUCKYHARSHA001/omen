# gui/boot.py
import tkinter as tk
from tkinter import *
import random
import math
from PIL import Image, ImageTk, ImageDraw
from gui.styles import *

class OmenBootSequence(tk.Toplevel):
    def __init__(self, parent, on_complete_callback):
        super().__init__(parent)
        self.on_complete = on_complete_callback
        self.title("OMEN // INITIALIZATION")
        self.overrideredirect(True)
        
        self.w, self.h = 850, 530
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f"{self.w}x{self.h}+{int((sw-self.w)/2)}+{int((sh-self.h)/2)}")
        
        self.canvas = tk.Canvas(self, bg=OMEN_BG, bd=0, highlightthickness=0)
        self.canvas.pack(fill=BOTH, expand=True)
        
        self.particles = []
        self.modules = [
            "✔ Core HUD Engine Online", "✔ Telemetry State Arrays Initialized", 
            "✔ Deep EXIF & Metadata Core Armed", "✔ Asynchronous Threat Vector Matrices Online", 
            "✔ Multi-Thread Kill-Switch Active", "✔ OMEN Tactical AI Companion Sync Complete"
        ]
        self.loaded_modules = []
        self.frame_step = 0
        self.progress = 0.0
        
        self.init_quantum_particles()
        self.animate_hud()

    def init_quantum_particles(self):
        cx, cy = 425, 140
        for i in range(650):
            angle = random.uniform(0, 2 * math.pi)
            radius = random.uniform(250, 450)
            target_angle = random.uniform(0, 2 * math.pi)
            target_radius = random.uniform(38, 55)
            
            self.particles.append({
                "x": cx + math.cos(angle) * radius,
                "y": cy + math.sin(angle) * radius,
                "tx": cx + math.cos(target_angle) * target_radius,
                "ty": cy + math.sin(target_angle) * target_radius,
                "speed": random.uniform(0.04, 0.09),
                "phase": random.uniform(0, 100)
            })

    def animate_hud(self):
        self.frame_step += 1
