# utils.py

import requests

def fetch_json(url):
    try:
        return requests.get(url, timeout=10).json()
    except:
        return None
