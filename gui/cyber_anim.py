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
