import tkinter as tk
from tkinter import messagebox, ttk
import secrets
import string
import re
import ctypes

# --- FIX BLURRINESS (DPI AWARENESS) ---
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass # Fallback for non-Windows or older systems

class CyberGuardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CyberGuard Suite")
        self.root.geometry("500x600")
        
        # Theme State
        self.dark_mode = False
        
        # Theme Palettes
        self.themes = {
            "light": {"bg": "#F0F2F5", "card": "#FFFFFF", "text": "#1C1E21", "sub": "#606770", "accent": "#1877F2"},
            "dark": {"bg": "#18191A", "card": "#242526", "text": "#E4E6EB", "sub": "#B0B3B8", "accent": "#2D88FF"}
        }
        
        self.setup_ui()
        self.apply_theme()

    def setup_ui(self):
        # Header Frame
        self.header_frame = tk.Frame(self.root)
        self.header_frame.pack(fill="x", padx=20, pady=20)

        self.title_lbl = tk.Label(self.header_frame, text="🛡️ CyberGuard", font=("Segoe UI", 18, "bold"))
        self.title_lbl.pack(side="left")

        self.theme_btn = tk.Button(self.header_frame, text="🌙 Dark Mode", command=self.toggle_theme, 
                                   font=("Segoe UI", 9), bd=0, cursor="hand2", padx=10)
        self.theme_btn.pack(side="right")

        # Main Card (Container)
        self.card = tk.Frame(self.root, padx=30, pady=30, relief="flat")
        self.card.pack(pady=10, padx=40, fill="both", expand=True)

        # Password Entry
        tk.Label(self.card, text="PASSWORD ANALYSIS", font=("Segoe UI", 8, "bold"), name="sub1").pack(anchor="w")
        self.pass_entry = tk.Entry(self.card, font=("Consolas", 14), bd=1, relief="solid")
        self.pass_entry.pack(pady=(5, 15), fill="x", ipady=8)
        self.pass_entry.bind("<KeyRelease>", self.update_analysis)

        # Status & Progress
        self.status_lbl = tk.Label(self.card, text="Status: Waiting for input...", font=("Segoe UI", 10))
        self.status_lbl.pack()
        
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.progress = ttk.Progressbar(self.card, length=300, mode="determinate")
        self.progress.pack(pady=10, fill="x")

        # Generator Slider
        tk.Label(self.card, text="ADJUST LENGTH", font=("Segoe UI", 8, "bold"), name="sub2").pack(anchor="w", pady=(20, 0))
        self.len_slider = tk.Scale(self.card, from_=8, to=32, orient="horizontal", sliderrelief="flat")
        self.len_slider.set(16)
        self.len_slider.pack(fill="x", pady=5)

        # Buttons
        self.gen_btn = tk.Button(self.card, text="Generate Secure Password", command=self.generate, 
                                 font=("Segoe UI", 10, "bold"), fg="white", bg="#1877F2", 
                                 activebackground="#1565C0", bd=0, cursor="hand2")
        self.gen_btn.pack(pady=(30, 10), fill="x", ipady=10)

        self.copy_btn = tk.Button(self.card, text="Copy to Clipboard", command=self.copy, 
                                  font=("Segoe UI", 9), bd=0, cursor="hand2")
        self.copy_btn.pack(fill="x")

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        self.apply_theme()

    def apply_theme(self):
        t = self.themes["dark" if self.dark_mode else "light"]
        self.root.configure(bg=t["bg"])
        self.header_frame.configure(bg=t["bg"])
        self.title_lbl.configure(bg=t["bg"], fg=t["text"])
        self.theme_btn.configure(text="☀️ Light Mode" if self.dark_mode else "🌙 Dark Mode", bg=t["card"], fg=t["text"])
        
        self.card.configure(bg=t["card"])
        self.pass_entry.configure(bg=t["bg"], fg=t["text"], insertbackground=t["text"])
        self.status_lbl.configure(bg=t["card"], fg=t["sub"])
        self.len_slider.configure(bg=t["card"], fg=t["text"], highlightthickness=0, troughcolor=t["bg"])
        self.copy_btn.configure(bg=t["card"], fg=t["accent"])
        
        # Update labels with name tags
        for child in self.card.winfo_children():
            if isinstance(child, tk.Label) and "sub" in str(child):
                child.configure(bg=t["card"], fg=t["sub"])

    def get_strength(self, pwd):
        if not pwd: return ("IDLE", "#757575", 0)
        score = sum([len(pwd) >= 10, re.search("[A-Z]", pwd) is not None, 
                     re.search("[0-9]", pwd) is not None, re.search("[!@#$%^&*]", pwd) is not None])
        levels = {1: ("Vulnerable", "#D32F2F", 25), 2: ("Weak", "#F57C00", 50), 
                  3: ("Secure", "#1976D2", 75), 4: ("Strong", "#388E3C", 100)}
        return levels.get(score, ("Too Short", "#D32F2F", 10))

    def update_analysis(self, event):
        text, color, val = self.get_strength(self.pass_entry.get())
        self.status_lbl.config(text=f"Strength: {text}", fg=color)
        self.style.configure("Horizontal.TProgressbar", background=color)
        self.progress['value'] = val

    def generate(self):
        chars = string.ascii_letters + string.digits + "!@#$%^&*"
        pwd = ''.join(secrets.choice(chars) for _ in range(self.len_slider.get()))
        self.pass_entry.delete(0, tk.END)
        self.pass_entry.insert(0, pwd)
        self.update_analysis(None)

    def copy(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.pass_entry.get())
        self.copy_btn.config(text="✅ Copied!", fg="#388E3C")
        self.root.after(1500, lambda: self.copy_btn.config(text="Copy to Clipboard", fg=self.themes["dark" if self.dark_mode else "light"]["accent"]))

if __name__ == "__main__":
    root = tk.Tk()
    app = CyberGuardApp(root)
    root.mainloop()