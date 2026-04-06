import tkinter as tk
from PIL import Image, ImageTk, ImageOps
import os, random, time
import pyautogui
import threading

# ===== CONFIG =====
ASSETS_FOLDER = "C:\\Users\\cryan\\Downloads\\Cy-Vix.exe-20260406T153314Z-1-001\\Cy-Vix.exe\\assets\\sprites"  # Subfolders: idle, walk, nuzzle, sit
MEMES_FOLDER = "C:\\Users\\cryan\\Downloads\\Cy-Vix.exe-20260406T153314Z-1-001\\Cy-Vix.exe\\assets\\memes"    # Put your furry meme PNG/JPG images here
ANIM_DELAYS = {"idle": 180, "walk": 100, "nuzzle": 120, "sit": 250}
SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()
SPEED = 5
MOUSE_HIJINKS_CHANCE = 0.02
MEME_CHANCE = 0.01  # 1% chance per move tick to spawn a meme window

FURRY_MESSAGES = [
    "Awoo! 🦊",
    "UwU~",
    "Nuzzle time!",
    "Sniff sniff~",
    "Furry vibes incoming!",
    "Squee!",
]

class CyVix:
    def __init__(self, assets_folder=ASSETS_FOLDER, memes_folder=MEMES_FOLDER):
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True, "-transparentcolor", "white")

        # Load animations
        self.animations = {}
        for anim in os.listdir(assets_folder):
            path = os.path.join(assets_folder, anim)
            if os.path.isdir(path):
                frames = []
                for f in sorted(os.listdir(path)):
                    if f.endswith(".png"):
                        img = Image.open(os.path.join(path, f)).convert("RGBA")
                        frames.append(img)
                if frames:
                    self.animations[anim] = frames

        self.current_anim = "idle"
        self.frame_index = 0
        self.direction = 1

        # Pet label
        self.label = tk.Label(self.root, bd=0, bg='white')
        self.label.pack()

        # Position
        self.x, self.y = random.randint(100, SCREEN_WIDTH-200), random.randint(100, SCREEN_HEIGHT-200)
        self.dest_x, self.dest_y = self.x, self.y

        self.memes = []
        if os.path.exists(memes_folder):
            for f in os.listdir(memes_folder):
                if f.lower().endswith((".png",".jpg",".jpeg",".gif")):
                    self.memes.append(os.path.join(memes_folder,f))

        # Start loops
        self.update_frame()
        self.move_pet()
        self.root.mainloop()

    # Animate frames
    def update_frame(self):
        frame_img = self.animations[self.current_anim][self.frame_index]
        if self.direction == -1:
            frame_img = ImageOps.mirror(frame_img)
        tk_frame = ImageTk.PhotoImage(frame_img)
        self.label.configure(image=tk_frame)
        self.label.image = tk_frame
        self.frame_index = (self.frame_index + 1) % len(self.animations[self.current_anim])
        delay = ANIM_DELAYS.get(self.current_anim, 100)
        self.root.after(delay, self.update_frame)

    # Move pet and trigger events
    def move_pet(self):
        if abs(self.x - self.dest_x) < 5 and abs(self.y - self.dest_y) < 5:
            choice = random.random()
            if choice < 0.1:
                self.set_animation("nuzzle")
                self.dest_x, self.dest_y = self.x, self.y
            elif choice < 0.2:
                self.set_animation("sit")
                self.dest_x, self.dest_y = self.x, self.y
            else:
                self.set_animation("walk")
                self.dest_x = random.randint(50, SCREEN_WIDTH-100)
                self.dest_y = random.randint(50, SCREEN_HEIGHT-100)
        else:
            dx = self.dest_x - self.x
            dy = self.dest_y - self.y
            self.direction = 1 if dx >= 0 else -1
            self.x += SPEED if dx > 0 else -SPEED
            self.y += SPEED if dy > 0 else -SPEED

        self.x = max(0, min(self.x, SCREEN_WIDTH-100))
        self.y = max(0, min(self.y, SCREEN_HEIGHT-100))
        self.root.geometry(f"+{int(self.x)}+{int(self.y)}")

        # Random mouse hijinks
        if random.random() < MOUSE_HIJINKS_CHANCE:
            threading.Thread(target=self.hijack_mouse).start()

        # Random meme window spawn
        if self.memes and random.random() < MEME_CHANCE:
            threading.Thread(target=self.spawn_meme_window).start()

        self.root.after(50, self.move_pet)

    def set_animation(self, anim_name):
        if anim_name != self.current_anim and anim_name in self.animations:
            self.current_anim = anim_name
            self.frame_index = 0

    # Temporarily move the cursor
    def chase_mouse(self):
        mx, my = pyautogui.position()

        dx = mx - self.x
        dy = my - self.y

        # Move toward mouse
        self.direction = 1 if dx >= 0 else -1
        self.x += dx * 0.1
        self.y += dy * 0.1

        self.set_animation("walk")

    # If close → "grab"
        if abs(dx) < 30 and abs(dy) < 30:
            self.set_animation("nuzzle")
            self.fake_mouse_grab()

    def fake_mouse_grab(self):
        for _ in range(20):  # ~1 second
            x, y = pyautogui.position()
            # small playful jitter instead of real control
            pyautogui.moveTo(x + random.randint(-10,10), y + random.randint(-10,10), duration=0.05)
            time.sleep(0.05)

    # Open a small meme window
    def spawn_meme_window(self):
        img_path = random.choice(self.memes)
        window = tk.Toplevel()
        window.attributes("-topmost", True)
        window.geometry(f"200x200+{random.randint(0, SCREEN_WIDTH-200)}+{random.randint(0, SCREEN_HEIGHT-200)}")
        window.overrideredirect(True)
        img = Image.open(img_path).resize((200, 200))
        tk_img = ImageTk.PhotoImage(img)
        lbl = tk.Label(window, image=tk_img)
        lbl.image = tk_img
        lbl.pack()
        # Auto-close after a few seconds
        window.after(random.randint(3000, 7000), window.destroy)

    def spawn_meme_window(self):
        img_path=random.choice(self.memes)
        window=tk.Toplevel()
        window.attributes("-topmost", True)
        window.geometry(f"200x200+{random.randint(0, SCREEN_WIDTH-200)}+{random.randint(0, SCREEN_HEIGHT-200)}")
        window.overrideredirect(True)
        img = Image.open(img_path).resize((200,200))
        tk_img = ImageTk.PhotoImage(img)
        lbl=tk.Label(window,image=tk_img)
        lbl.image=tk_img
        lbl.pack()
        window.after(random.randint(3000,7000),window.destroy)

    if random.random() < 0.01:
        self.chase_mouse()

if __name__ == "__main__":
    CyVix()