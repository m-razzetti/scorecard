# logos.py

import os
import requests
from PIL import Image
from config import LOGO_DIR

def get_logo(url):
    if not url:
        return None

    fname = os.path.join(LOGO_DIR, url.split("/")[-1])

    if not os.path.exists(fname):
        try:
            content = requests.get(url, timeout=10).content
            with open(fname, "wb") as f:
                f.write(content)
        except:
            return None

    try:
        return Image.open(fname).convert("RGBA")
    except:
        return None
