# framebuffer.py

from config import FB_PATH
from PIL import Image

def fb_write(img):
    if img.mode != "RGB":
        img = img.convert("RGB")

    rgb = img.tobytes()
    out = bytearray()

    # RGB → BGRX8888
    for i in range(0, len(rgb), 3):
        r, g, b = rgb[i:i+3]
        out += bytes([b, g, r, 0])

    with open(FB_PATH, "wb") as f:
        f.write(out)
