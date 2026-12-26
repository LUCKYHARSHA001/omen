import customtkinter as ctk

# Configure theme 🎨
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class OmenMainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("OMEN Forensic GUI 🕵️‍♂️⚡")
        self.geometry("650x550")

        # -------------------------------------------------------------
        # 1. CTkScrollableFrame for Listing Extracted Files 📜📦
        # -------------------------------------------------------------
        self.file_scroll_frame = ctk.CTkScrollableFrame(
            master=self, 
            width=600, 
            height=220, 
            label_text="Extracted Evidence Files 📂✨"
        )
        self.file_scroll_frame.pack(padx=20, pady=15, fill="both", expand=True)

        # Populating list with sample evidence items 🧪
        for i in range(1, 21):
            file_btn = ctk.CTkButton(
                master=self.file_scroll_frame, 
                text=f"📁 Evidence_Artifact_{i:02d}.png (GPS & EXIF parsed) ✅", 
                anchor="w",
                fg_color="#2B2B2B",
                hover_color="#3A3A3A"
            )
            file_btn.pack(padx=10, pady=4, fill="x")

        # -------------------------------------------------------------
        # 2. CTkTextbox for Real-time Forensic Logs 📝🚀
        # -------------------------------------------------------------
        self.log_label = ctk.CTkLabel(master=self, text="Forensic Analysis Output Logs ⚡:", font=("Arial", 14, "bold"))
        self.log_label.pack(padx=20, anchor="w")

        # CTkTextbox comes with an integrated auto-scrollbar! 📜
        self.log_box = ctk.CTkTextbox(master=self, width=600, height=180, wrap="word")
        self.log_box.pack(padx=20, pady=(5, 20), fill="both", expand=True)
        
        # Populate log entries 🪵
        self.log_box.insert("0.0", "--- OMEN SYSTEM FORENSIC ENGINE INITIALIZED --- 🚀\n")
        for line in range(1, 16):
            self.log_box.insert("end", f"[SYSTEM LOG {line:02d}] Scanning signature... Magic bytes verified! 🔍✅\n")

if __name__ == "__main__":
    app = OmenMainWindow()
    app.mainloop()