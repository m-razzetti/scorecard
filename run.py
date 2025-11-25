#!/usr/bin/env python3

import time
from datetime import datetime
from PIL import Image, ImageDraw

from config import (
    WIDTH, HEIGHT,
    GAMES_PER_PAGE, PAGE_DURATION, REFRESH_EVERY
)

from framebuffer import fb_write
from espn import get_cfb_today
from espn_nfl import get_nfl_today
from cfp import fetch_cfp_rankings
from logos import get_logo
from render import (
    render_cfp_page,
    render_game_page,
    render_local_weather
)
from local_weather import get_local_weather


# ============================================================
# DAY LOGIC
# ============================================================

def day_mode():
    d = datetime.now().strftime("%A").upper()
    if d == "MONDAY": return "NFL"
    if d in ("TUESDAY", "WEDNESDAY"): return "CFP_ONLY"
    if d == "THURSDAY": return "BOTH"
    if d in ("FRIDAY", "SATURDAY"): return "CFB"
    if d == "SUNDAY": return "NFL"
    return "CFB"


# ============================================================
# MAIN LOOP
# ============================================================

def main():
    last_refresh = 0
    last_page = time.time()
    page_idx = 0
    pages = []

    while True:

        if time.time() - last_refresh >= REFRESH_EVERY:
            last_refresh = time.time()
            mode = day_mode()
            print(f"[SCHEDULE] Mode = {mode}")

            pages = []
            week = {}
            rankings = {}

            # CFP
            if mode == "CFP_ONLY":
                rankings = fetch_cfp_rankings()
                pages.append(("CFP", None))

            # Today's games
            week_nfl = get_nfl_today() if mode in ("NFL", "BOTH") else {}
            week_cfb = get_cfb_today() if mode in ("CFB", "BOTH") else {}

            # Merge
            if mode == "NFL":
                week = week_nfl
            elif mode == "CFB":
                week = week_cfb
            elif mode == "BOTH":
                week = week_nfl.copy()
                for k, v in week_cfb.items():
                    week.setdefault(k, []).extend(v)
            elif mode == "CFP_ONLY":
                week = {}

            # Logos
            for day in week:
                for g in week[day]:
                    g["away_logo_img"] = get_logo(g["away_logo"])
                    g["home_logo_img"] = get_logo(g["home_logo"])

            # Build pages
            game_pages = []
            for day in sorted(week.keys()):
                for i in range(0, len(week[day]), GAMES_PER_PAGE):
                    game_pages.append((day, week[day][i:i+GAMES_PER_PAGE]))

            # Add games
            pages.extend(game_pages)

            # If <4 games, alternate with weather page
            if len(game_pages) < 4:
                wx = get_local_weather()
                pages_with_weather = []
                for gp in game_pages:
                    pages_with_weather.append(gp)
                    pages_with_weather.append(("WX", wx))
                pages = pages_with_weather

            last_page = time.time()
            page_idx = 0

        # No pages?
        if not pages:
            img = Image.new("RGB", (WIDTH, HEIGHT), (0,0,0))
            draw = ImageDraw.Draw(img)
            draw.text((20,20), "NO GAMES TODAY", fill=(255,255,255))
            fb_write(img)
            time.sleep(REFRESH_EVERY)
            continue

        # Rotate pages
        if time.time() - last_page >= PAGE_DURATION:
            page_idx = (page_idx + 1) % len(pages)
            last_page = time.time()

        # Render
        img = Image.new("RGB", (WIDTH, HEIGHT), (0,0,0))
        tag, payload = pages[page_idx]

        if tag == "CFP":
            render_cfp_page(img)
        elif tag == "WX":
            render_local_weather(img, payload)
        else:
            render_game_page(img, tag, payload)

        fb_write(img)
        time.sleep(0.03)


if __name__ == "__main__":
    main()
