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
        cx, cy = 425, 140

        frame_buffer = Image.new("RGBA", (self.w, self.h), (5, 5, 8, 255))
        draw = ImageDraw.Draw(frame_buffer)

        pulse = int(abs(math.sin(self.frame_step * 0.08)) * 60)
        draw.ellipse([cx-75, cy-75, cx+75, cy+75], fill=(124, 58, 237, int(pulse/2)), outline=None)

        for p in self.particles:
            p["phase"] += 0.1
            drift_x = math.sin(p["phase"]) * 1.5
            drift_y = math.cos(p["phase"]) * 1.5
            
            p["x"] += (p["tx"] - p["x"]) * p["speed"] + drift_x
            p["y"] += (p["ty"] - p["y"]) * p["speed"] + drift_y
            
            p_color = (6, 182, 212, 255) if random.random() > 0.4 else (124, 58, 237, 255)
            draw.ellipse([p["x"]-1, p["y"]-1, p["x"]+1, p["y"]+1], fill=p_color, outline=None)

        if self.frame_step > 30:
            draw.ellipse([cx-4, cy-4, cx+4, cy+4], fill=(6, 182, 212, 255))

        self.tk_image = ImageTk.PhotoImage(frame_buffer)
        self.canvas.delete("all")
        self.canvas.create_image(0, 0, image=self.tk_image, anchor="nw")

        if self.frame_step > 30:
            self.canvas.create_text(425, 225, text="OMEN", font=FONT_HEAVY, fill=OMEN_TEXT)
            self.canvas.create_text(425, 260, text="DIGITAL FORENSICS INTELLIGENCE SUITE", font=FONT_TACTICAL, fill=OMEN_MUTED)

            if self.progress < 100: self.progress += 3.5
            self.canvas.create_rectangle(225, 295, 625, 297, fill="#12121A")
            self.canvas.create_rectangle(225, 295, 225 + int(self.progress * 4), 297, fill=OMEN_GLOW)
            
            msg = "SNIFFING METADATA WORKSPACE CORES..." if self.progress < 100 else "TACTICAL SUITE MANIFEST COMPLETE"
            self.canvas.create_text(425, 315, text=msg, font=FONT_TACTICAL, fill=OMEN_TEXT)

        if self.frame_step > 35 and len(self.loaded_modules) < len(self.modules):
            if self.frame_step % 4 == 0:
                self.loaded_modules.append(self.modules[len(self.loaded_modules)])

        for idx, mod in enumerate(self.loaded_modules):
            col, row = idx % 2, idx // 2
            self.canvas.create_text(220 if col == 0 else 490, 350 + (row * 26), text=mod, font=FONT_TACTICAL, fill=OMEN_GLOW, anchor="w")

        if self.frame_step > 95:
            self.withdraw()
            self.on_complete()
            self.destroy()
            return

        self.after(16, self.animate_hud)

# Alias to prevent import mismatches
QuantumBootScreen = OmenBootSequence