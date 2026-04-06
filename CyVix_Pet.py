import tkinter as tk
from PIL import Image, ImageTk
import pyautogui, random

class CyVix:
    def __init__(self):
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True, "-transparentcolor", "white")
        
        # Placeholder: Replace 'fox.gif' with your actual asset
        self.img = tk.PhotoImage(file="assets/fox_idle.gif")
        self.label = tk.Label(self.root, image=self.img, bg='white', bd=0)
        self.label.pack()
        
        self.x, self.y = 500, 500
        self.run()

    def run(self):
        mx, my = pyautogui.position()
        # "Nuzzle" logic: Follow mouse if close
        if abs(self.x - mx) < 200:
            self.x += (mx - self.x) * 0.05
            self.y += (my - self.y) * 0.05
        
        self.root.geometry(f"+{int(self.x)}+{int(self.y)}")
        self.root.after(50, self.run)

if __name__ == "__main__":
    pet = CyVix()
    pet.root.mainloop()