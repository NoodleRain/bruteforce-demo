import tkinter as tk
from tkinter import messagebox
import hashlib
import itertools
import random
import threading
import time
import pyttsx3  # Text-to-speech

# --- Dictionary list ---
dictionary_words = ["1234", "password", "letmein", "qwerty", "apple", "123456", "admin", "welcome", "football", "letmein", "123123", "monkey", "dragon", "sunshine", "iloveyou",
                    "princess", "baseball", "shadow", "master", "hello", "freedom", "login", "password", "123456789", "12345678", "12345", "1234567", "qwerty", "abc123",
                    "football", "monkey", "letmein", "shadow", "master", "666666", "qwertyuiop", "123321", "mustang", "123123", "welcome", "dragon", "sunshine", "princess",
                    "azerty", "trustno1", "000000", "password1", "login", "admin", "solo", "1q2w3e", "starwars", "flower", "hottie", "loveme", "zaq1zaq1", "baseball", "superman",
                    "hello", "freedom", "whatever", "qazwsx", "michael", "football1", "computer", "internet", "jordan", "pokemon", "killer", "batman", "cheese", "1qaz2wsx", "qwerty123",
                    "monkey1", "123qwe", "qwert", "summer", "jennifer", "nicole", "biteme", "purple", "maggie", "tigger", "sunshine1", "andrew", "daniel", "liverpool", "asdfgh", "111111",
                    "1234", "123", "1q2w3e4r", "q1w2e3", "hello123", "freedom1", "flower1", "hannah", "hockey", "love123", "123abc", "jessica", "matthew", "cookie", "chocolate", "a123456",
                    "anthony", "michelle", "ginger", "taylor", "asdf1234", "jordan23", "computer1", "sunflower", "lovers", "qwerty1", "robert", "soccer",
                    "1qazxsw2", "pokemon123", "11111", "mickey", "pepper", "killer1", "summer123", "12345a", "princess1"]

# --- Hash function ---
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# --- Dictionary Attack ---
def dictionary_attack(target_hash, output_box):
    output_box.insert(tk.END, "\n[+] Dictionary Attack Initiated...\n", "green")
    for word in dictionary_words:
        guess_hash = hash_password(word)
        output_box.insert(tk.END, f"[*] Trying: {word}\n", "normal")
        output_box.see(tk.END)
        output_box.update()
        time.sleep(0.2)
        if guess_hash == target_hash:
            output_box.insert(tk.END, f"\n[✔] Password Cracked (dictionary): {word}\n", "success")
            return True
    output_box.insert(tk.END, "[-] Not found in dictionary.\n", "fail")
    return False

# --- Brute Force Attack ---
def brute_force_attack(chars, max_length, target_hash, output_box):
    output_box.insert(tk.END, "\n[+] Brute Force Attack Initiated...\n", "green")
    for length in range(1, max_length + 1):
        for attempt in itertools.product(chars, repeat=length):
            guess = "".join(attempt)
            guess_hash = hash_password(guess)
            output_box.insert(tk.END, f"[*] Trying: {guess}\n", "normal")
            output_box.see(tk.END)
            output_box.update()
            time.sleep(0.03)
            if guess_hash == target_hash:
                output_box.insert(tk.END, f"\n[✔] Password Cracked (brute force): {guess}\n", "success")
                return True
    output_box.insert(tk.END, "[-] Not found with brute force.\n", "fail")
    return False

# --- Matrix Rain Animation ---
class MatrixRain:
    def __init__(self, canvas, width, height, font_size=15, density=50):
        self.canvas = canvas
        self.width = width
        self.height = height
        self.font_size = font_size
        self.density = density
        self.columns = density
        self.drops = [random.randint(-20, 0) for _ in range(self.columns)]
        self.running = True
        self.chars = "01abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ@#$%&*"

    def update(self):
        if not self.running:
            return
        self.canvas.delete("all")
        for i, y in enumerate(self.drops):
            char = random.choice(self.chars)
            x = i * self.font_size
            self.canvas.create_text(x, y*self.font_size, text=char, fill="lime", font=("Consolas", self.font_size, "bold"))
            self.drops[i] = y + 1 if y*self.font_size < self.height else 0
        self.canvas.after(50, self.update)

    def stop(self):
        self.running = False

# --- Main attack function ---
def start_attack(password, output_box, matrix):
    target_hash = hash_password(password)

    # Dictionary attack
    found = dictionary_attack(target_hash, output_box)
    if found:
        matrix.stop()
        return

    # Brute force attack
    found = brute_force_attack("abcdefghijklmnopqrstuvwxyz", 5, target_hash, output_box)
    if found:
        matrix.stop()
        return

    # Long deep scan simulation
    output_box.insert(tk.END, "\n[!] Password not found... running advanced hacking sequence...\n", "yellow")
    output_box.update()
    for i in range(40):
        output_box.insert(tk.END, f"[*] Deep attempt {i+1}/40...\n", "normal")
        output_box.see(tk.END)
        output_box.update()
        time.sleep(0.1)
    output_box.insert(tk.END, "\n[-] Attack failed. Password too strong!\n", "fail")
    matrix.stop()

# --- Intro Screen with Voice ---
def show_intro(root, on_done):
    intro_frame = tk.Frame(root, bg="black")
    intro_frame.pack(fill="both", expand=True)

    title_text = "⚠️ Welcome to BruteForce Attack ⚠️"
    message_text = ("Your system security will be tested. "
                    "Only proceed if you dare to witness the power of brute force attacks...")

    title = tk.Label(intro_frame, text=title_text, fg="red", bg="black",
                     font=("Consolas", 28, "bold"))
    title.pack(expand=True)
    message = tk.Label(intro_frame, text=message_text, fg="lime", bg="black",
                       font=("Consolas", 14))
    message.pack(expand=True)

    # Voice introduction
    def speak_intro():
        engine = pyttsx3.init()
        engine.setProperty('rate', 130)  # slower, scary voice
        engine.setProperty('volume', 1.0)
        engine.say("Warning. Welcome to Brute Force Attack. "
                   "Your security is about to be tested. Only proceed if you dare.")
        engine.runAndWait()

    threading.Thread(target=speak_intro).start()

    # Hide intro after 5 seconds
    def hide_intro():
        intro_frame.destroy()
        on_done()

    root.after(5000, hide_intro)

# --- GUI Setup ---
def run_gui():
    root = tk.Tk()
    root.title("🎬 BruteForce Demo 🎬")
    root.configure(bg="black")
    root.geometry("1000x600")

    def init_main_window():
        # Left side: console
        frame_left = tk.Frame(root, bg="black")
        frame_left.pack(side="left", padx=10, pady=10)

        tk.Label(frame_left, text="Enter a password to crack:", fg="lime", bg="black",
                 font=("Consolas", 12)).pack(pady=5)
        entry = tk.Entry(frame_left, show="*", width=30, font=("Consolas", 12), bg="black",
                         fg="lime", insertbackground="lime")
        entry.pack(pady=5)

        output_box = tk.Text(frame_left, height=25, width=70, bg="black", fg="lime", insertbackground="lime",
                             font=("Consolas", 11))
        output_box.pack(pady=10)

        output_box.tag_config("green", foreground="lime")
        output_box.tag_config("yellow", foreground="yellow")
        output_box.tag_config("success", foreground="cyan", font=("Consolas", 12, "bold"))
        output_box.tag_config("fail", foreground="red", font=("Consolas", 12, "bold"))
        output_box.tag_config("normal", foreground="lime")

        # Right side: matrix bits
        frame_right = tk.Frame(root, bg="black")
        frame_right.pack(side="right", padx=10, pady=10)
        canvas = tk.Canvas(frame_right, width=400, height=500, bg="black")
        canvas.pack()

        # Powerful matrix rain
        matrix = MatrixRain(canvas, 400, 500, font_size=15, density=80)
        matrix.update()

        def on_start():
            password = entry.get()
            if not password:
                messagebox.showwarning("Input Error", "Please enter a password.")
                return
            thread = threading.Thread(target=start_attack, args=(password, output_box, matrix))
            thread.start()

        tk.Button(frame_left, text="Start Attack", command=on_start, bg="black", fg="red",
                  font=("Consolas", 12, "bold")).pack(pady=5)

    # Show intro with voice
    show_intro(root, init_main_window)

    root.mainloop()

if __name__ == "__main__":
    run_gui()
