import cv2
from PIL import Image
import numpy as np
import os

def sheet_to_gif(image_path, output_gif="output.gif", target_size=128, duration=100):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY_INV)
    kernel = np.ones((3,3), np.uint8)
    thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    frames = []
    for cnt in sorted(contours, key=lambda c: (cv2.boundingRect(c)[1], cv2.boundingRect(c)[0])):
        x, y, w, h = cv2.boundingRect(cnt)
        if w < 20 or h < 20:
            continue
        sprite = img[y:y+h, x:x+w]
        size = max(w, h)
        square = np.zeros((size, size, 3), dtype=np.uint8)
        x_offset = (size - w) // 2
        y_offset = (size - h) // 2
        square[y_offset:y_offset+h, x_offset:x_offset+w] = sprite
        square_resized = cv2.resize(square, (target_size, target_size))
        frames.append(Image.fromarray(cv2.cvtColor(square_resized, cv2.COLOR_BGR2RGB)))

    frames[0].save(output_gif, save_all=True, append_images=frames[1:], duration=duration, loop=0)
    print(f"GIF saved as {output_gif} with {len(frames)} frames!")

# Example usage:
sheet_to_gif(r"C:\Users\cryan\Downloads\Cy-Vix.exe-20260406T153314Z-1-001\Cy-Vix.exe\assets\sprites\cyvix_sheet.png", "cyvix.gif", target_size=128, duration=100)