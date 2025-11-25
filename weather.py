# weather.py

from utils import fetch_json
from config import NOAA_POINT_URL

def get_weather(lat, lon):
    try:
        point = NOAA_POINT_URL.format(lat=lat, lon=lon)
        meta = fetch_json(point)
        if not meta or "properties" not in meta:
            return None

        fc_url = meta["properties"]["forecast"]
        fc = fetch_json(fc_url)
        if not fc:
            return None

        p = fc["properties"]["periods"][0]
        temp = p.get("temperature", "")
        desc = p.get("shortForecast", "")
        wind = p.get("windSpeed", "")
        return f"{temp}°F • {desc} • {wind}"
    except Exception as e:
        return None
