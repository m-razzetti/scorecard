# local_weather.py

from utils import fetch_json

# NOAA endpoint for 30014 Covington GA
NOAA_POINT = "https://api.weather.gov/points/33.596,-83.860"

def get_local_weather():
    """Fetch local weather for ZIP 30014 from NOAA."""
    meta = fetch_json(NOAA_POINT)
    if not meta or "properties" not in meta:
        return "Weather unavailable"

    url = meta["properties"]["forecastHourly"]
    fc = fetch_json(url)
    if not fc:
        return "Weather unavailable"

    periods = fc["properties"]["periods"][:2]  # next ~6 hours

    lines = []
    for p in periods:
        t = p["temperature"]
        u = p["temperatureUnit"]
        d = p["shortForecast"]
        w = p["windSpeed"]
        tm = p["startTime"][11:16]

        lines.append(f"{tm}  {t}°{u}  {d}  {w}")

    return "\n".join(lines)
