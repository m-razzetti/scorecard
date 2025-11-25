# espn_nfl.py

from datetime import datetime, timezone
from utils import fetch_json
from dateutil import parser   # <-- FIXED universal ESPN time parsing

NFL_SCOREBOARD = (
    "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard"
)


def fetch_nfl_scoreboard_today():
    """Fetch ONLY today's NFL scoreboard."""
    now = datetime.now(timezone.utc)
    date_str = now.strftime("%Y%m%d")
    return fetch_json(f"{NFL_SCOREBOARD}?dates={date_str}")


def extract_events(data):
    if not data or "events" not in data:
        return []
    return data["events"]


def get_team_conf(team):
    try:
        return team["team"]["conference"]["name"].upper()
    except:
        return "NFL"


def get_nfl_odds(event):
    try:
        comp = event["competitions"][0]
        if "odds" not in comp or not comp["odds"]:
            return None
        odd = comp["odds"][0]
        spread = odd.get("details", "")
        ou = odd.get("overUnder")
        return f"{spread} • O/U {ou}" if ou else spread
    except:
        return None


def get_nfl_today():
    """Return ONLY today's NFL games, grouped by weekday name."""
    data = fetch_nfl_scoreboard_today()
    events = extract_events(data)
    games_by_day = {}

    for ev in events:
        comp = ev["competitions"][0]

        # SAFE universal ESPN datetime parser (fixes Monday bug)
        ko = parser.parse(comp["date"])

        away = comp["competitors"][0]
        home = comp["competitors"][1]

        venue = comp.get("venue", {})
        lat = venue.get("latitude")
        lon = venue.get("longitude")

        odds = get_nfl_odds(ev)
        day = ko.strftime("%A").upper()

        games_by_day.setdefault(day, []).append({
            "kickoff": ko,
            "date": ko.strftime("%a %m/%d %I:%M %p"),

            "away": away["team"]["displayName"],
            "home": home["team"]["displayName"],

            "away_logo": away["team"]["logo"],
            "home_logo": home["team"]["logo"],

            "away_conf": get_team_conf(away),
            "home_conf": get_team_conf(home),

            "away_rank": None,
            "home_rank": None,

            "odds": odds,
            "lat": lat,
            "lon": lon,
            "weather": None,
        })

    return games_by_day
