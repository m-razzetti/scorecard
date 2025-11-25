# render.py

from PIL import ImageDraw, ImageFont
from config import (
    WIDTH, HEIGHT,
    FONT_PATH, FONT_MED, FONT_SMALL, FONT_HEADER,
    CONF_COLORS
)
from cfp import fetch_cfp_rankings


def load_fonts():
    font = ImageFont.truetype(FONT_PATH, FONT_MED)
    small = ImageFont.truetype(FONT_PATH, FONT_SMALL)
    head = ImageFont.truetype(FONT_PATH, FONT_HEADER)
    return font, small, head


# ============================================================
# CFP PAGE
# ============================================================

def render_cfp_page(img):
    draw = ImageDraw.Draw(img)
    font, small, head = load_fonts()

    draw.text(
        (20, 10),
        "CFP Rankings • College Football",
        font=head, fill=(255, 255, 255)
    )

    y = 70
    rank_data = fetch_cfp_rankings()
    for team, rnk in sorted(rank_data.items(), key=lambda x: x[1]):
        draw.text(
            (20, y),
            f"{rnk}. {team}",
            font=font,
            fill=(255, 255, 0) if rnk <= 4 else (255,255,255)
        )
        y += 55
        if y > HEIGHT - 60:
            break


# ============================================================
# GAME PAGE (no weather)
# ============================================================

def render_game_page(img, day, games):
    draw = ImageDraw.Draw(img)
    font, small, head = load_fonts()

    # Determine sport
    first = games[0]
    if first["away_conf"] == "NFL" or first["home_conf"] == "NFL":
        sport = "NFL Football"
    else:
        sport = "College Football"

    draw.text((20, 10), f"{day.title()} • {sport}",
              font=head, fill=(255,255,255))

    y = 60
    for g in games:

        # Conf bar
        col = CONF_COLORS.get(g["away_conf"], (100,100,100))
        draw.rectangle([0, y, 8, y + 110], fill=col)

        # Logos
        if g["away_logo_img"]:
            l = g["away_logo_img"].resize((48, 48))
            img.paste(l, (10, y + 10), l)
        if g["home_logo_img"]:
            l = g["home_logo_img"].resize((48, 48))
            img.paste(l, (WIDTH - 58, y + 10), l)

        # Names
        away = g["away"]
        home = g["home"]
        if g["away_rank"]:
            away = f"#{g['away_rank']} {away}"
        if g["home_rank"]:
            home = f"#{g['home_rank']} {home}"

        draw.text((70, y + 10),
                  f"{away} vs {home}",
                  font=font, fill=(255,255,255))

        draw.text((70, y + 48),
                  g["date"],
                  font=small, fill=(200,200,200))

        if g["odds"]:
            draw.text((70, y + 75),
                      g["odds"],
                      font=small, fill=(255,255,0))

        y += 100


# ============================================================
# LOCAL WEATHER PAGE (ZIP 30014)
# ============================================================

def render_local_weather(img, text):
    draw = ImageDraw.Draw(img)
    font, small, head = load_fonts()

    draw.text((20, 10), "Weather • 30014",
              font=head, fill=(150,200,255))

    y = 70
    for line in text.split("\n"):
        draw.text((20, y), line, font=font, fill=(255,255,255))
        y += 50
