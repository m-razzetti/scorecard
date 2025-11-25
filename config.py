# config.py

import os

FB_PATH = "/dev/fb0"
WIDTH = 800
HEIGHT = 480

FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_MED = 30
FONT_SMALL = 22
FONT_HEADER = 32

GAMES_PER_PAGE = 4
PAGE_DURATION = 10
REFRESH_EVERY = 900  # 15 minutes

LOGO_DIR = "logos"
os.makedirs(LOGO_DIR, exist_ok=True)

SCOREBOARD_BASE = "https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard"
CFP_BASE        = "https://site.api.espn.com/apis/v2/sports/football/college-football/rankings"

NOAA_POINT_URL = "https://api.weather.gov/points/{lat},{lon}"

CONF_COLORS = {
    "SEC": (0, 102, 204),
    "ACC": (255, 0, 0),
    "BIG TEN": (128, 0, 255),
    "BIG 12": (230, 200, 0),
    "PAC-12": (0, 160, 160),
    "AMERICAN": (0, 180, 0),
    "MWC": (0, 180, 0),
    "SUN BELT": (0, 180, 0),
    "MAC": (0, 180, 0),
    "INDEPENDENT": (128, 128, 128)
}
