import tkinter as tk
import math
import random

class DynamicNetworkMesh(tk.Canvas):
    def __init__(self, parent, num_nodes=28, max_dist=90, text="", **kwargs):
        super().__init__(parent, bg="#0B101D", highlightthickness=0, **kwargs)
        self.num_nodes = num_nodes
        self.max_dist = max_dist
        self.nodes = []
        self.bind("<Configure>", self.on_resize)
        self.running = True
        self.after(50, self.animate)

    def on_resize(self, event):
        w, h = event.width, event.height
        if not self.nodes and w > 10 and h > 10:
            for _ in range(self.num_nodes):
                self.nodes.append({
                    'x': random.uniform(10, w - 10),
                    'y': random.uniform(10, h - 10),
                    'vx': random.uniform(-0.8, 0.8),
                    'vy': random.uniform(-0.8, 0.8),
                    'radius': random.uniform(1.5, 3.0)
                })

    def animate(self):
        if not self.running:
            return
            
        w, h = self.winfo_width(), self.winfo_height()
        if w > 20 and h > 20 and self.nodes:
            self.delete("all")
            
            # Update Node Particle Coordinates 📍
            for node in self.nodes:
                node['x'] += node['vx']
                node['y'] += node['vy']

                if node['x'] <= 5 or node['x'] >= w - 5: node['vx'] *= -1
                if node['y'] <= 5 or node['y'] >= h - 5: node['vy'] *= -1

            # Compute Spatial Proximity Edges (O(N^2) Distance Metric) 📐
            for i in range(len(self.nodes)):
                n1 = self.nodes[i]
                for j in range(i + 1, len(self.nodes)):
                    n2 = self.nodes[j]
                    dx = n1['x'] - n2['x']
                    dy = n1['y'] - n2['y']
                    dist = math.sqrt(dx * dx + dy * dy)

                    if dist < self.max_dist:
                        # Dynamic Alpha Line Simulation via Tactical Blue Palette
                        intensity = int(255 * (1.0 - (dist / self.max_dist)))
                        color_hex = f"#00{intensity:02x}ff" if intensity > 80 else "#002b4d"
                        self.create_line(n1['x'], n1['y'], n2['x'], n2['y'], fill=color_hex, width=1)

            # Render Nodes 🟢
            for node in self.nodes:
                r = node['radius']
                self.create_oval(node['x']-r, node['y']-r, node['x']+r, node['y']+r, fill="#00D8FF", outline="")

        self.after(35, self.animate)


class TacticalSonarScanner(tk.Canvas):
    """Tactical Radar Sweep Engine with Ping Blips & Vector Crosshairs 🎯⚡"""
    def __init__(self, parent, width=220, height=180, **kwargs):
        super().__init__(parent, width=width, height=height, bg="#0B101D", highlightthickness=0, **kwargs)
        self.angle = 0
        self.w, self.h = width, height
        self.cx, self.cy = width // 2, height // 2
        
        # Target Blip Coordinates 📍
        self.targets = [
            (self.cx + 40, self.cy - 30),
            (self.cx - 50, self.cy + 25),
            (self.cx + 20, self.cy + 45)
        ]
        self.animate()

    def animate(self):
        self.delete("all")
        
        # Concentric Calibration Grids 📐
        for r in [25, 50, 75]:
            self.create_oval(self.cx - r, self.cy - r, self.cx + r, self.cy + r, outline="#1E293B", width=1)

        # Crosshairs 🎯
        self.create_line(self.cx - 85, self.cy, self.cx + 85, self.cy, fill="#15233B", dash=(2, 4))
        self.create_line(self.cx, self.cy - 85, self.cx, self.cy + 85, fill="#15233B", dash=(2, 4))

        # Trigonometric Vector Sweeper 📡
        rad = math.radians(self.angle)
        sweep_x = self.cx + 78 * math.cos(rad)
        sweep_y = self.cy + 78 * math.sin(rad)

        # Radar Sweep Vector
        self.create_line(self.cx, self.cy, sweep_x, sweep_y, fill="#00D8FF", width=2)

        # Render Active Target Blips 🎯
        for tx, ty in self.targets:
            self.create_oval(tx - 3, ty - 3, tx + 3, ty + 3, fill="#00FF66", outline="")
            self.create_oval(tx - 6, ty - 6, tx + 6, ty + 6, outline="#00FF66", width=1)

        self.angle = (self.angle + 5) % 360
        self.after(30, self.animate)


class ActivityWaveform(tk.Canvas):
    """Dynamic Real-Time Spectrum Analyzer Bar Graph Visualizer 📊⚡"""
    def __init__(self, parent, height=40, **kwargs):
        super().__init__(parent, height=height, bg="#070B14", highlightthickness=0, **kwargs)
        self.phase = 0
        self.animate()

    def animate(self):
        self.delete("all")
        w = self.winfo_width()
        h = self.winfo_height()
        
        if w > 20:
            bars = 32
            bar_width = w / bars
            for i in range(bars):
                # Harmonic Sine Wave Function 🌊
                val = (math.sin(self.phase + (i * 0.4)) + 1) / 2
                bar_h = val * (h - 8) + 4
                x0 = i * bar_width + 2
                y0 = h - bar_h
                x1 = x0 + bar_width - 3
                y1 = h
                self.create_rectangle(x0, y0, x1, y1, fill="#0077B6", outline="")

        self.phase += 0.15
        self.after(50, self.animate)
       
# Legacy Compatibility Layer 🛡️
CyberPulseRadar = TacticalSonarScanner
NeonGlitchHeader = DynamicNetworkMesh