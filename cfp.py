# cfp.py

from config import CFP_BASE
from utils import fetch_json

def fetch_cfp_rankings():
    data = fetch_json(CFP_BASE)

    if not data or "rankings" not in data:
        return {}

    for poll in data["rankings"]:
        if poll.get("name") == "College Football Playoff Rankings":
            out = {}
            for t in poll.get("ranks", []):
                rank = t.get("rank")
                school = t.get("team", {}).get("displayName")
                if school:
                    out[school.upper()] = rank
            return out

    return {}
