"""Collect live telemetry for the HUD. Any source that fails keeps its previous value."""
import datetime
import json
import os
import time
import urllib.request

from stats import streaks

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.environ.get("HUD_DATA", os.path.join(HERE, "data.json"))
USER = "Skyhunter03"
LEETCODE_USER = "Sky_Hunter"
TOKEN = os.environ.get("GITHUB_TOKEN", "")

d = json.load(open(PATH)) if os.path.exists(PATH) else {}


def _open(req, tries=3):
    """Retry transient network errors with a short backoff (1s, 2s)."""
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.load(r)
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 ** i)


def post(url, body, headers):
    return _open(urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "User-Agent": "skyhunter-hud", **headers}))


def get(url, headers=None):
    return _open(urllib.request.Request(url, headers={"User-Agent": "skyhunter-hud", **(headers or {})}))


# --- LeetCode solved count ---
try:
    q = {"query": "query($u:String!){matchedUser(username:$u){submitStatsGlobal{acSubmissionNum{difficulty count}}}}", "variables": {"u": LEETCODE_USER}}
    r = post("https://leetcode.com/graphql", q, {"Referer": "https://leetcode.com"})
    nums = {x["difficulty"]: x["count"] for x in r["data"]["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]}
    d["leetcode_solved"] = nums["All"]
    d["leetcode_split"] = [nums.get("Easy", 0), nums.get("Medium", 0), nums.get("Hard", 0)]
    print("leetcode ok", nums)
except Exception as e:
    print("leetcode failed:", e)

# --- GitHub contribution calendar (includes private counts when the profile setting is on) ---
try:
    q = {"query": "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}", "variables": {"u": USER}}
    r = post("https://api.github.com/graphql", q, {"Authorization": f"bearer {TOKEN}"})
    cal = r["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = [[day["contributionCount"] for day in w["contributionDays"]] for w in cal["weeks"]]
    days = [(day["date"], day["contributionCount"]) for w in cal["weeks"] for day in w["contributionDays"]]
    today = (datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)).date().isoformat()
    days = [x for x in days if x[0] <= today]
    streak, longest, active_n, last_active = streaks(days, today)
    d.update(weeks=weeks, first_date=cal["weeks"][0]["contributionDays"][0]["date"], year_total=cal["totalContributions"], streak=streak, longest=longest,
             active_days=active_n, last_active=last_active,
             best_day=max((c for _, c in days), default=0))
    print("github ok", cal["totalContributions"], "streak", streak)
except Exception as e:
    print("github failed:", e)

# --- latest FunFibe release ---
try:
    r = get(f"https://api.github.com/repos/{USER}/FunFibe-releases/releases/latest", {"Authorization": f"bearer {TOKEN}"} if TOKEN else None)
    d["funfibe_version"] = r["tag_name"]
    print("release ok", r["tag_name"])
except Exception as e:
    print("release failed:", e)

d["generated_at"] = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
json.dump(d, open(PATH, "w"), indent=1)
