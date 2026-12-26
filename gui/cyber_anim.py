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
