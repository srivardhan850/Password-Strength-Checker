import customtkinter as ctk
import re
import math

class EnterprisePasswordChecker(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Window Setup ---
        self.title("Enterprise Security: Password Strength Analyzer")
        self.geometry("650x550")
        ctk.set_appearance_mode("dark")  # Force Dark Theme
        ctk.set_default_color_theme("blue")

        # --- Brute Force Constants ---
        # Assuming an offline attack capable of 100 Billion guesses per second
        self.GUESSES_PER_SECOND = 100_000_000_000 

        self.setup_ui()

    def setup_ui(self):
        # Main Frame
        self.main_frame = ctk.CTkFrame(self, corner_radius=15)
        self.main_frame.pack(pady=20, padx=20, fill="both", expand=True)

        # Title
        self.title_label = ctk.CTkLabel(self.main_frame, text="Password Strength Checker", 
                                        font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.pack(pady=(20, 10))

        # Password Entry
        self.password_entry = ctk.CTkEntry(self.main_frame, placeholder_text="Enter your password...",
                                           show="*", width=400, height=45, font=ctk.CTkFont(size=16))
        self.password_entry.pack(pady=10)
        # Bind the real-time check to every key release
        self.password_entry.bind("<KeyRelease>", self.evaluate_password)

        # Show/Hide Password Checkbox
        self.show_pass_var = ctk.BooleanVar(value=False)
        self.show_pass_cb = ctk.CTkCheckBox(self.main_frame, text="Show Password", 
                                            variable=self.show_pass_var, command=self.toggle_password_visibility)
        self.show_pass_cb.pack(pady=(0, 20))

        # Strength Meter (Progress Bar)
        self.progress_bar = ctk.CTkProgressBar(self.main_frame, width=400, height=15, corner_radius=10)
        self.progress_bar.set(0)
        self.progress_bar.pack(pady=10)

        # Strength Label
        self.strength_label = ctk.CTkLabel(self.main_frame, text="Strength: N/A", 
                                           font=ctk.CTkFont(size=18, weight="bold"))
        self.strength_label.pack(pady=5)

        # Brute Force Time Label
        self.time_label = ctk.CTkLabel(self.main_frame, text="Est. Time to Crack: 0 seconds", 
                                       text_color="gray", font=ctk.CTkFont(size=14))
        self.time_label.pack(pady=5)

        # Suggestions Box
        self.suggestions_box = ctk.CTkTextbox(self.main_frame, width=500, height=120, corner_radius=10, state="disabled")
        self.suggestions_box.pack(pady=20)

    def toggle_password_visibility(self):
        if self.show_pass_var.get():
            self.password_entry.configure(show="")
        else:
            self.password_entry.configure(show="*")

    def evaluate_password(self, event=None):
        pwd = self.password_entry.get()
        
        if not pwd:
            self.reset_ui()
            return

        # 1. Calculate Character Pool Size (R)
        pool = 0
        suggestions = []
        has_lower = bool(re.search(r'[a-z]', pwd))
        has_upper = bool(re.search(r'[A-Z]', pwd))
        has_digits = bool(re.search(r'\d', pwd))
        has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', pwd))

        if has_lower: pool += 26
        if has_upper: pool += 26
        if has_digits: pool += 10
        if has_special: pool += 32

        # 2. Policy & Suggestion Generation
        if len(pwd) < 12:
            suggestions.append("- Increase length to at least 12 characters.")
        if not has_upper:
            suggestions.append("- Add uppercase letters.")
        if not has_lower:
            suggestions.append("- Add lowercase letters.")
        if not has_digits:
            suggestions.append("- Add numbers.")
        if not has_special:
            suggestions.append("- Add special characters (!@#$%).")

        if not suggestions:
            suggestions.append("✓ Excellent! Your password meets all policy requirements.")

        # 3. Calculate Entropy and Brute Force Time
        length = len(pwd)
        combinations = pool ** length if pool > 0 else 0
        entropy = length * math.log2(pool) if pool > 0 else 0
        
        seconds_to_crack = combinations / self.GUESSES_PER_SECOND
        crack_time_str = self.format_time(seconds_to_crack)

        # 4. Update UI based on Score
        self.update_ui(entropy, crack_time_str, suggestions)

    def format_time(self, seconds):
        if seconds < 1: return "Instantly"
        if seconds < 60: return f"{int(seconds)} seconds"
        if seconds < 3600: return f"{int(seconds/60)} minutes"
        if seconds < 86400: return f"{int(seconds/3600)} hours"
        if seconds < 31536000: return f"{int(seconds/86400)} days"
        years = int(seconds/31536000)
        if years > 1_000_000: return "Millions of years (Highly Secure)"
        return f"{years} years"

    def update_ui(self, entropy, crack_time_str, suggestions):
        # Map entropy to progress bar (assuming ~100 bits is max needed for visualization)
        progress = min(entropy / 100, 1.0)
        self.progress_bar.set(progress)

        # Enterprise thresholds based on bits of entropy
        if entropy < 40:
            color = "#FF4C4C"  # Red
            strength = "WEAK"
        elif entropy < 70:
            color = "#FFD700"  # Yellow
            strength = "MEDIUM"
        else:
            color = "#00CC66"  # Green
            strength = "STRONG"

        self.progress_bar.configure(progress_color=color)
        self.strength_label.configure(text=f"Strength: {strength}", text_color=color)
        self.time_label.configure(text=f"Est. Time to Crack: {crack_time_str}")

        # Update Suggestions
        self.suggestions_box.configure(state="normal")
        self.suggestions_box.delete("1.0", "end")
        self.suggestions_box.insert("1.0", "\n".join(suggestions))
        self.suggestions_box.configure(state="disabled")

    def reset_ui(self):
        self.progress_bar.set(0)
        self.strength_label.configure(text="Strength: N/A", text_color="white")
        self.time_label.configure(text="Est. Time to Crack: 0 seconds")
        self.suggestions_box.configure(state="normal")
        self.suggestions_box.delete("1.0", "end")
        self.suggestions_box.configure(state="disabled")

if __name__ == "__main__":
    app = EnterprisePasswordChecker()
    app.mainloop()

