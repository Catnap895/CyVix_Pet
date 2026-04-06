import os, requests, random
from bs4 import BeautifulSoup

MEMES_FOLDER = "C:\\Users\\cryan\\Downloads\\Cy-Vix.exe-20260406T153314Z-1-001\\Cy-Vix.exe\\assets\\memes"
os.makedirs(MEMES_FOLDER, exist_ok=True)

# Example: search and download some furry images from a safe website
SEARCH_URL = "https://www.pixiv.net/en/tags/furry/artworks"  # Example placeholder

# For a real API, you would use an image search API with queries like "furry"
# Here is a simple placeholder for downloading a few sample images
SAMPLE_IMAGES = [
    "https://imgur.com/t/furry_art/",
    "https://www.pixiv.net/en/tags/furry"
]

for url in SAMPLE_IMAGES:
    name = url.split("/")[-1]
    path = os.path.join(MEMES_FOLDER, name)
    try:
        r = requests.get(url)
        with open(path, "wb") as f:
            f.write(r.content)
        print(f"Downloaded {name}")
    except:
        print(f"Failed: {url}")