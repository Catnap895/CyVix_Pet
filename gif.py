from PIL import Image
import os

# 1️⃣ Folder with all your sprites
sprite_folder = r"C:\Users\cryan\Downloads\Cy-Vix.exe-20260406T153314Z-1-001\Cy-Vix.exe\assets\sprites\sit"
output_gif = r"C:\Users\cryan\Downloads\Cy-Vix.exe-20260406T153314Z-1-001\Cy-Vix.exe\cyvix_sit.gif"

# 2️⃣ Load all PNGs in order
frames = []
for filename in sorted(os.listdir(sprite_folder)):
    if filename.endswith(".png"):
        path = os.path.join(sprite_folder, filename)
        img = Image.open(path).convert("RGBA")  # keep transparency
        frames.append(img)

# 3️⃣ Save as GIF
frames[0].save(
    output_gif,
    save_all=True,
    append_images=frames[1:],
    duration=200,  # milliseconds per frame
    loop=0,        # 0 = infinite
    disposal=2     # ensures transparent backgrounds work
)

print(f"✅ GIF saved at {output_gif} with {len(frames)} frames!")