import tkinter as tk
import random
import time
from tkinter import messagebox
from PIL import Image, ImageTk   # pip install pillow


class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Fruit Memory Puzzle")

        # ---------- Force 9:12 Window ----------
        win_w, win_h = 540, 720   # 9:12 ratio
        screen_w = root.winfo_screenwidth()
        screen_h = root.winfo_screenheight()
        x = (screen_w // 2) - (win_w // 2)
        y = (screen_h // 2) - (win_h // 2)

        self.root.geometry(f"{win_w}x{win_h}+{x}+{y}")
        self.root.configure(bg="#000000")
        self.root.resizable(False, False)

        self.buttons = []
        self.flipped = []
        self.matches = 0
        self.attempts = 0
        self.start_time = None
        self.images = {}
        self.hidden_img = None

        # ---------- Title ----------
        title = tk.Label(root, text="🍓 Fruit Memory Puzzle 🍉",
                         font=("Arial", 22, "bold"), bg="#000000", fg="#00f9ff")
        title.pack(pady=10)

        # ---------- Game Board ----------
        self.frame = tk.Frame(root, bg="#000000")
        self.frame.pack(pady=10)

        # ---------- Fruit images ----------
        fruits = ["apple.png", "banana.png", "cherry.png",
                  "grape.png", "mango.png", "orange.png"]

        # duplicate pairs (12 cards total)
        self.values = fruits * 2
        random.shuffle(self.values)

        # preload resized images
        for f in fruits:
            img = Image.open(f"images/{f}")
            img = img.resize((120, 120))   # bigger cards
            self.images[f] = ImageTk.PhotoImage(img)

        # hidden card back image
        back = Image.open("images/back.png")
        back = back.resize((120, 120))
        self.hidden_img = ImageTk.PhotoImage(back)

        # Neon border colors
        neon_colors = [
            "#ff0099", "#00f9ff", "#39ff14", "#faff00",
            "#ff4d00", "#9d00ff", "#00ffea", "#ff3131"
        ]

        # create grid (3 rows × 4 columns = 12 cards)
        for i in range(12):
            color = random.choice(neon_colors)

            card_frame = tk.Frame(self.frame,
                                  bd=8, relief="ridge",
                                  bg=color,
                                  highlightthickness=4,
                                  highlightbackground=color,
                                  highlightcolor=color)
            card_frame.grid(row=i // 4, column=i % 4, padx=15, pady=15)

            btn = tk.Button(card_frame, image=self.hidden_img,
                            command=lambda i=i: self.flip_card(i),
                            relief="flat", bd=0,
                            bg="#000000", activebackground="#111111")
            btn.pack()

            self.buttons.append(btn)

        # ---------- Status ----------
        self.status = tk.Label(root, text="Find all pairs!",
                               font=("Arial", 18, "bold"),
                               bg="#000000", fg="#ffffff")
        self.status.pack(pady=5)

        # ---------- Stats at bottom ----------
        self.stats = tk.Label(root, text="⏱️ 00:00   🎯 0",
                              font=("Arial", 16, "bold"),
                              bg="#000000", fg="#39ff14")
        self.stats.pack(side="bottom", pady=15)

        self.update_timer()

    def flip_card(self, index):
        if self.start_time is None:
            self.start_time = time.time()

        if len(self.flipped) == 2 or self.buttons[index]["state"] == "disabled":
            return

        card_name = self.values[index]
        self.buttons[index].configure(image=self.images[card_name])
        self.flipped.append(index)

        if len(self.flipped) == 2:
            self.attempts += 1
            self.update_stats()   # update immediately
            self.root.after(1000, self.check_match)

    def check_match(self):
        i, j = self.flipped
        if self.values[i] != self.values[j]:
            self.buttons[i].configure(image=self.hidden_img)
            self.buttons[j].configure(image=self.hidden_img)
        else:
            self.matches += 1
            self.buttons[i]["state"] = "disabled"
            self.buttons[j]["state"] = "disabled"
            if self.matches == 6:
                elapsed = int(time.time() - self.start_time)
                mins, secs = divmod(elapsed, 60)
                messagebox.showinfo("🎉 Congrats!",
                                    f"You matched all fruits!\n\n⏱️ {mins:02d}:{secs:02d}\n🎯 Attempts: {self.attempts}")
                self.status.configure(text="🎯 Game Over: You Win!", fg="yellow")
        self.flipped = []

    def update_stats(self):
        elapsed = int(time.time() - self.start_time) if self.start_time else 0
        mins, secs = divmod(elapsed, 60)
        self.stats.configure(
            text=f"⏱️ {mins:02d}:{secs:02d}   🎯 {self.attempts}"
        )

    def update_timer(self):
        self.update_stats()
        self.root.after(1000, self.update_timer)


# ---------- Run ----------
if __name__ == "__main__":
    root = tk.Tk()
    game = MemoryGame(root)
    root.mainloop()
