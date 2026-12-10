import streamlit as st
import numpy as np
import pandas as pd
import requests
from io import StringIO
from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

st.set_page_config(page_title="Degen Edge Sim", page_icon="🏈", layout="centered")

st.markdown("""
<style>
.block-container { padding-top: 1.0rem; padding-bottom: 2rem; max-width: 680px; }
div[data-testid="stMetricValue"] { font-size: 1.35rem; }
.live-card {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 9px 11px;
    font-size: 0.79rem;
    line-height: 1.4;
    margin-top: 4px;
    margin-bottom: 10px;
}
.live-card-hdr {
    font-weight: 700;
    color: #e6edf3;
    margin-bottom: 3px;
}
.live-pick {
    color: #7ee787;
    font-weight: 600;
}
.badge-out { color: #ff6b6b; font-weight: 700; }
.badge-q { color: #ffd43b; font-weight: 700; }
</style>
""", unsafe_allow_html=True)

TEAMS = [
    "Arizona", "Atlanta", "Baltimore", "Buffalo", "Carolina", "Chicago",
    "Cincinnati", "Cleveland", "Dallas", "Denver", "Detroit", "Green Bay",
    "Houston", "Indianapolis", "Jacksonville", "Kansas City", "Las Vegas",
    "LA Chargers", "LA Rams", "Miami", "Minnesota", "New England",
    "New Orleans", "NY Giants", "NY Jets", "Philadelphia", "Pittsburgh",
    "San Francisco", "Seattle", "Tampa Bay", "Tennessee", "Washington"
]

TEAM_TO_ESPN = {
    "Arizona": "Arizona Cardinals", "Atlanta": "Atlanta Falcons",
    "Baltimore": "Baltimore Ravens", "Buffalo": "Buffalo Bills",
    "Carolina": "Carolina Panthers", "Chicago": "Chicago Bears",
    "Cincinnati": "Cincinnati Bengals", "Cleveland": "Cleveland Browns",
    "Dallas": "Dallas Cowboys", "Denver": "Denver Broncos",
    "Detroit": "Detroit Lions", "Green Bay": "Green Bay Packers",
    "Houston": "Houston Texans", "Indianapolis": "Indianapolis Colts",
    "Jacksonville": "Jacksonville Jaguars", "Kansas City": "Kansas City Chiefs",
    "Las Vegas": "Las Vegas Raiders", "LA Chargers": "Los Angeles Chargers",
    "LA Rams": "Los Angeles Rams", "Miami": "Miami Dolphins",
    "Minnesota": "Minnesota Vikings", "New England": "New England Patriots",
    "New Orleans": "New Orleans Saints", "NY Giants": "New York Giants",
    "NY Jets": "New York Jets", "Philadelphia": "Philadelphia Eagles",
    "Pittsburgh": "Pittsburgh Steelers", "San Francisco": "San Francisco 49ers",
    "Seattle": "Seattle Seahawks", "Tampa Bay": "Tampa Bay Buccaneers",
    "Tennessee": "Tennessee Titans", "Washington": "Washington Commanders"
}

# (Venue, IsDome, Lat, Lon, Stadium IANA Timezone)
TEAM_COORDS = {
    "Arizona": ("Glendale, AZ (Dome)", True, 33.5276, -112.2626, "America/Phoenix"),
    "Atlanta": ("Atlanta, GA (Dome)", True, 33.7554, -84.4006, "America/New_York"),
    "Baltimore": ("Baltimore, MD", False, 39.2780, -76.6227, "America/New_York"),
    "Buffalo": ("Orchard Park, NY", False, 42.7738, -78.7870, "America/New_York"),
    "Carolina": ("Charlotte, NC", False, 35.2258, -80.8528, "America/New_York"),
    "Chicago": ("Chicago, IL", False, 41.8623, -87.6167, "America/Chicago"),
    "Cincinnati": ("Cincinnati, OH", False, 39.0955, -84.5161, "America/New_York"),
    "Cleveland": ("Cleveland, OH", False, 41.5061, -81.6995, "America/New_York"),
    "Dallas": ("Arlington, TX (Dome)", True, 32.7473, -97.0945, "America/Chicago"),
    "Denver": ("Denver, CO", False, 39.7439, -105.0201, "America/Denver"),
    "Detroit": ("Detroit, MI (Dome)", True, 42.3400, -83.0456, "America/Detroit"),
    "Green Bay": ("Green Bay, WI", False, 44.5013, -88.0622, "America/Chicago"),
    "Houston": ("Houston, TX (Dome)", True, 29.6847, -95.4107, "America/Chicago"),
    "Indianapolis": ("Indianapolis, IN (Dome)", True, 39.7601, -86.1639, "America/Indiana/Indianapolis"),
    "Jacksonville": ("Jacksonville, FL", False, 30.3239, -81.6373, "America/New_York"),
    "Kansas City": ("Kansas City, MO", False, 39.0489, -94.4839, "America/Chicago"),
    "Las Vegas": ("Las Vegas, NV (Dome)", True, 36.0909, -115.1833, "America/Los_Angeles"),
    "LA Chargers": ("Inglewood, CA (Dome)", True, 33.9535, -118.3390, "America/Los_Angeles"),
    "LA Rams": ("Inglewood, CA (Dome)", True, 33.9535, -118.3390, "America/Los_Angeles"),
    "Miami": ("Miami Gardens, FL", False, 25.9580, -80.2389, "America/New_York"),
    "Minnesota": ("Minneapolis, MN (Dome)", True, 44.9736, -93.2575, "America/Chicago"),
    "New England": ("Foxborough, MA", False, 42.0909, -71.2643, "America/New_York"),
    "New Orleans": ("New Orleans, LA (Dome)", True, 29.9511, -90.0812, "America/Chicago"),
    "NY Giants": ("East Rutherford, NJ", False, 40.8128, -74.0742, "America/New_York"),
    "NY Jets": ("East Rutherford, NJ", False, 40.8128, -74.0742, "America/New_York"),
    "Philadelphia": ("Philadelphia, PA", False, 39.9008, -75.1675, "America/New_York"),
    "Pittsburgh": ("Pittsburgh, PA", False, 40.4468, -80.0158, "America/New_York"),
    "San Francisco": ("Santa Clara, CA", False, 37.4033, -121.9694, "America/Los_Angeles"),
    "Seattle": ("Seattle, WA", False, 47.5952, -122.3316, "America/Los_Angeles"),
    "Tampa Bay": ("Tampa Bay, FL", False, 27.9759, -82.5033, "America/New_York"),
    "Tennessee": ("Nashville, TN", False, 36.1665, -86.7713, "America/Chicago"),
    "Washington": ("Landover, MD", False, 38.9076, -76.8645, "America/New_York")
}

USER_TIMEZONES = {
    "Pacific (PT)": "America/Los_Angeles",
    "Mountain (MT)": "America/Denver",
    "Central (CT)": "America/Chicago",
    "Eastern (ET)": "America/New_York",
    "Alaska (AKT)": "America/Anchorage",
    "Hawaii (HT)": "Pacific/Honolulu"
}

TZ_SHORT = {
    "America/Los_Angeles": "PT",
    "America/Denver": "MT",
    "America/Phoenix": "MST",
    "America/Chicago": "CT",
    "America/New_York": "ET",
    "America/Detroit": "ET",
    "America/Indiana/Indianapolis": "ET",
    "America/Anchorage": "AKT",
    "Pacific/Honolulu": "HT"
}

KICKOFF_SLOTS = [
    ("10:00 AM PT / 1:00 PM ET (Early Sunday)", time(10, 0)),
    ("1:05 PM PT / 4:05 PM ET (Late Sunday)", time(13, 5)),
    ("1:25 PM PT / 4:25 PM ET (Late Sunday)", time(13, 25)),
    ("5:15 PM PT / 8:15 PM ET (TNF / MNF)", time(17, 15)),
    ("5:20 PM PT / 8:20 PM ET (SNF)", time(17, 20)),
    ("1:30 PM PT / 4:30 PM ET (Sat / Holiday)", time(13, 30)),
    ("6:30 AM PT / 9:30 AM ET (International)", time(6, 30))
]

S_UP = np.array([
    2.0, 4.5, 6.5, 8.5, 11.5, 13.5, 15.2, 16.5, 18.2, 19.3,
    20.8, 22.0, 23.3, 25.2, 26.5, 28.8, 30.2, 32.2, 33.6, 35.8,
    38.8, 42.5, 45.8, 49.5, 53.0, 56.5, 60.0, 999.0
], dtype=float)
S_VAL = np.array([
    0, 3, 6, 7, 10, 13, 14, 16, 17, 19,
    20, 21, 23, 24, 26, 27, 28, 30, 31, 34,
    35, 38, 42, 45, 49, 52, 56, 60
])

def map_score(x):
    return S_VAL[np.clip(np.searchsorted(S_UP, x, side="left"), 0, len(S_VAL) - 1)]

def skew_draws(z_draws, skew_alpha=0.14):
    """Applies mild right-skew (mean 0, std ~1) so median sits slightly below mean like real NFL scoring."""
    z_skew = z_draws + skew_alpha * (z_draws ** 2 - 1.0)
    return z_skew / np.sqrt(1.0 + 2.0 * (skew_alpha ** 2))

def map_score_calibrated(target_mean, std_dev, z_draws):
    """Applies right-skewed NFL scoring shape and calibrates pre-quantization shift to match target_mean."""
    z_adj = skew_draws(z_draws)
    raw_unshifted = np.maximum(0.0, target_mean + z_adj * std_dev)
    drift = float(np.mean(map_score(raw_unshifted))) - target_mean
    calibrated = np.maximum(0.0, (target_mean - drift) + z_adj * std_dev)
    return map_score(calibrated)

def prob_to_american(p):
    """Converts win probability (0-100) to fair American odds string."""
    p_clip = min(99.0, max(1.0, float(p))) / 100.0
    if p_clip >= 0.5:
        odds = -round((p_clip / (1.0 - p_clip)) * 100)
        return f"{odds}"
    odds = round(((1.0 - p_clip) / p_clip) * 100)
    return f"+{odds}"

INJURY_OPTIONS = [
    ("Healthy (0.0)", 0.0, 0.0, 1.00),
    ("QB1 Out — Priced In (0.0 | +15% SD)", 0.0, 0.0, 1.15),
    ("QB1 Out — Late Scratch (-4.5 | +15% SD)", -4.5, 0.0, 1.15),
    ("WR1 / RB1 Out (-1.5 Off)", -1.5, 0.0, 1.00),
    ("Multiple Starters Out (-3.0 Off)", -3.0, 0.0, 1.05),
    ("Def Starters Out — Priced In (+0.5 Opp)", 0.0, 0.5, 1.03),
    ("CB1 / Edge / LB Out — Late (+1.5 Opp)", 0.0, 1.5, 1.00),
    ("Multiple Defenders Out — Late (+2.0 Opp)", 0.0, 2.0, 1.00)
]

INJ_LABELS = [x[0] for x in INJURY_OPTIONS]
INJ_OWN = {x[0]: x[1] for x in INJURY_OPTIONS}
INJ_OPP = {x[0]: x[2] for x in INJURY_OPTIONS}
INJ_SDM = {x[0]: x[3] for x in INJURY_OPTIONS}

@st.cache_data(ttl=21600, show_spinner=False)
def load_tr():
    urls = {
        "off": "https://www.teamrankings.com/nfl/stat/points-per-game",
        "def": "https://www.teamrankings.com/nfl/stat/opponent-points-per-game",
        "pace": "https://www.teamrankings.com/nfl/stat/seconds-per-play",
        "rz": "https://www.teamrankings.com/nfl/stat/red-zone-scoring-pct",
        "to": "https://www.teamrankings.com/nfl/stat/turnover-margin-per-game"
    }
    out = {}
    for k, u in urls.items():
        try:
            html = requests.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=10).text
            df = pd.read_html(StringIO(html))[0]
            df.columns = [str(c).strip() for c in df.columns]
            sc = [c for c in df.columns if c.isdigit() and len(c) == 4][0]
            c = pd.DataFrame({"Team": df["Team"].astype(str).str.strip()})
            for src, dst in [(sc, "S"), ("Last 3", "L3"), ("Home", "H"), ("Away", "A")]:
                c[dst] = pd.to_numeric(df[src].astype(str).str.replace("%", "", regex=False), errors="coerce")
            out[k] = c.set_index("Team")
        except Exception:
            out[k] = None
    return out

@st.cache_data(ttl=1800, show_spinner=False)
def load_kickoff_weather(home_t, game_date_iso, kickoff_hhmm, user_tz_str):
    """Fetches hourly forecast at the home stadium's coordinates & local timezone, converted to user's timezone."""
    venue, is_dome, lat, lon, stadium_tz_str = TEAM_COORDS.get(
        home_t, (home_t, False, 39.0, -94.5, "America/Chicago")
    )
    user_tz = ZoneInfo(user_tz_str)
    stadium_tz = ZoneInfo(stadium_tz_str)

    # Parse user-entered kickoff date & time in user's timezone, then convert to stadium local time
    y, m, d = map(int, game_date_iso.split("-"))
    hh, mm = map(int, kickoff_hhmm.split(":"))
    dt_user = datetime(y, m, d, hh, mm, tzinfo=user_tz)
    dt_stadium = dt_user.astimezone(stadium_tz)

    u_abbr = TZ_SHORT.get(user_tz_str, dt_user.tzname() or "Local")
    s_abbr = TZ_SHORT.get(stadium_tz_str, dt_stadium.tzname() or "Venue")
    kickoff_display = f"{dt_user.strftime('%a %b %d, %I:%M %p')} {u_abbr} ({dt_stadium.strftime('%I:%M %p')} {s_abbr})"

    if is_dome:
        return (
            venue,
            kickoff_display,
            "Dome / Calm (0.0)",
            "Indoor climate-controlled stadium — zero wind or precipitation impact."
        )

    # Query Open-Meteo hourly forecast in the stadium's local timezone and average across the ~3-hour game window
    try:
        date_str = dt_stadium.strftime("%Y-%m-%d")
        u = (
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
            f"&hourly=temperature_2m,wind_speed_10m,wind_gusts_10m,precipitation_probability,precipitation"
            f"&temperature_unit=fahrenheit&wind_speed_unit=mph&timezone={stadium_tz_str}"
            f"&start_date={date_str}&end_date={date_str}"
        )
        r = requests.get(u, timeout=8).json()
        hourly = r.get("hourly", {})
        times = hourly.get("time", [])

        if not times:
            return (
                venue,
                kickoff_display,
                "Dome / Calm (0.0)",
                "Forecast window outside 16-day range — check closer to kickoff."
            )

        # Match kickoff hour and next 2 hours of gameplay
        start_hr = dt_stadium.hour
        idxs = [i for i, t in enumerate(times) if int(t.split("T")[1].split(":")[0]) in (start_hr, min(23, start_hr + 1), min(23, start_hr + 2))]
        if not idxs:
            idxs = [min(start_hr, len(times) - 1)]

        temps = [hourly["temperature_2m"][i] for i in idxs if hourly.get("temperature_2m")]
        winds = [hourly["wind_speed_10m"][i] for i in idxs if hourly.get("wind_speed_10m")]
        gusts = [hourly["wind_gusts_10m"][i] for i in idxs if hourly.get("wind_gusts_10m")]
        precips = [hourly["precipitation"][i] for i in idxs if hourly.get("precipitation")]
        pprobs = [hourly["precipitation_probability"][i] for i in idxs if hourly.get("precipitation_probability")]

        avg_temp = float(np.mean(temps)) if temps else 60.0
        avg_wind = float(np.mean(winds)) if winds else 0.0
        max_gust = float(np.max(gusts)) if gusts else avg_wind
        max_precip = float(np.max(precips)) if precips else 0.0
        max_pprob = int(np.max(pprobs)) if pprobs else 0

        # Effective wind incorporates sustained speed + gust factor
        eff_wind = max(avg_wind, avg_wind + 0.35 * max(0.0, max_gust - avg_wind))
        is_snow_or_heavy_rain = (max_precip >= 0.08 or max_pprob >= 65) and (avg_temp <= 34.0 or max_precip >= 0.20)

        cond_summary = f"{avg_temp:.0f}°F · {avg_wind:.0f} mph wind (gusts {max_gust:.0f} mph) · {max_pprob}% precip"

        if eff_wind >= 20.0 or (is_snow_or_heavy_rain and avg_temp <= 34.0):
            rec = "20+ mph / Snow (-4.5)"
            why = f"Kickoff Forecast: {cond_summary} — severe wind/wintry drag."
        elif eff_wind >= 16.0 or is_snow_or_heavy_rain:
            rec = "16–20 mph (-2.5)"
            why = f"Kickoff Forecast: {cond_summary} — strong passing/kicking drag."
        elif eff_wind >= 12.0:
            rec = "12–15 mph (-1.0)"
            why = f"Kickoff Forecast: {cond_summary} — mild deep-ball drag."
        else:
            rec = "Dome / Calm (0.0)"
            why = f"Kickoff Forecast: {cond_summary} — clean outdoor conditions."

        return venue, kickoff_display, rec, why
    except Exception:
        return (
            venue,
            kickoff_display,
            "Dome / Calm (0.0)",
            "Weather feed unavailable — verify pregame kickoff forecast."
        )

@st.cache_data(ttl=3600, show_spinner=False)
def load_espn_injuries():
    url = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries"
    data = {}
    try:
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10).json()
        for team_obj in r.get("injuries", []):
            t_name = team_obj.get("displayName", "")
            items = []
            for inj in team_obj.get("injuries", []):
                status = str(inj.get("status", "")).strip()
                if status.lower() in ["out", "doubtful", "questionable"]:
                    ath = inj.get("athlete", {})
                    name = ath.get("shortName") or ath.get("displayName", "Unknown")
                    pos = ath.get("position", {}).get("abbreviation", "")
                    items.append({"name": name, "pos": pos, "status": status})
            data[t_name] = items
    except Exception:
        pass
    return data

def get_script_rec(h_sprd, ou_tot, pace_d):
    abs_sprd = abs(h_sprd)
    if abs_sprd >= 10.0:
        return "Blowout (-0.25)", f"Spread {abs_sprd:.1f} pts — trailing team passes while leader milks clock."
    if ou_tot >= 49.5 and pace_d <= -0.3:
        return "Shootout (+0.35)", f"High total ({ou_tot}) + fast pace ({pace_d:+.2f}s) — correlated scoring."
    if ou_tot <= 41.5 or pace_d >= 0.6:
        return "Run Heavy (-0.15)", f"Low total ({ou_tot}) or slow pace ({pace_d:+.2f}s) — clock-control script."
    return "Normal Script (+0.20)", f"Balanced line ({abs_sprd:.1f} sprd / {ou_tot} O/U) — standard correlation."

def suggest_preset(inj_list):
    if not inj_list:
        return "Healthy (0.0)", "No Out/Questionable players listed."
    out_players = [p for p in inj_list if p["status"].lower() in ["out", "doubtful"]]
    q_players = [p for p in inj_list if p["status"].lower() == "questionable"]

    qb_out = [p for p in out_players if p["pos"] == "QB"]
    off_out = [p for p in out_players if p["pos"] in ["WR", "RB", "TE", "OT", "OG", "C", "OL"]]
    def_out = [p for p in out_players if p["pos"] in ["CB", "DE", "LB", "EDGE", "DT", "S", "DB", "DL"]]

    if qb_out:
        return "QB1 Out — Priced In (0.0 | +15% SD)", f"QB {qb_out[0]['name']} Out (Late Scratch if unpriced)."
    if len(def_out) >= 2 and len(off_out) == 0:
        return "Def Starters Out — Priced In (+0.5 Opp)", f"{len(def_out)} defenders Out (+0.5 opp; +2.0 if late scratch)."
    if len(off_out) >= 2:
        return "Multiple Starters Out (-3.0 Off)", f"{len(off_out)} offensive starters Out (Healthy if already priced)."
    if off_out:
        return "WR1 / RB1 Out (-1.5 Off)", f"{off_out[0]['pos']} {off_out[0]['name']} Out (Healthy if already priced)."
    if def_out:
        return "Def Starters Out — Priced In (+0.5 Opp)", f"{def_out[0]['pos']} {def_out[0]['name']} Out (+0.5 opp; +1.5 if late)."
    if q_players:
        return "Healthy (0.0)", f"{len(q_players)} Questionable — monitor pregame."
    return "Healthy (0.0)", "No key starters ruled out."

def render_team_injury_box(team_short, inj_data):
    full_name = TEAM_TO_ESPN.get(team_short, team_short)
    plist = inj_data.get(full_name, [])
    rec_preset, rec_reason = suggest_preset(plist)

    if not plist:
        body = "Clean — no Out/Questionable players listed."
    else:
        rows = []
        for p in plist[:5]:
            cls = "badge-out" if p["status"].lower() in ["out", "doubtful"] else "badge-q"
            tag = "OUT" if p["status"].lower() == "out" else ("DBT" if p["status"].lower() == "doubtful" else "Q")
            rows.append(f"<span class='{cls}'>[{tag}]</span> {p['pos']} {p['name']}")
        more = f" (+{len(plist)-5} more)" if len(plist) > 5 else ""
        body = f"{' · '.join(rows)}{more}"

    html = (
        f"<div class='live-card'>"
        f"<div class='live-card-hdr'>🏥 {team_short} Live Injury Report</div>"
        f"{body}<br>"
        f"<span class='live-pick'>💡 Recommended: {rec_preset}</span> — {rec_reason}"
        f"</div>"
    )
    st.markdown(html, unsafe_allow_html=True)

def get_metrics(tr, away, home, ou_tot):
    ap, hp, pdlt, ra, rh, ok = 22.4, 22.4, 0.0, 0.0, 0.0, False
    total_factor = 0.08 * (ou_tot - 45.0)
    asd = round(float(np.clip(9.6 + total_factor, 8.2, 12.8)), 1)
    hsd = round(float(np.clip(9.6 + total_factor, 8.2, 12.8)), 1)

    if tr.get("off") is not None and tr.get("def") is not None:
        o, d = tr["off"], tr["def"]
        if away in o.index and home in o.index:
            ok = True
            away_off_blend = 0.50 * (0.75 * o.loc[away, "S"] + 0.25 * o.loc[away, "A"]) + 0.50 * o.loc[away, "L3"]
            home_def_blend = 0.50 * (0.75 * d.loc[home, "S"] + 0.25 * d.loc[home, "H"]) + 0.50 * d.loc[home, "L3"]

            home_off_blend = 0.50 * (0.75 * o.loc[home, "S"] + 0.25 * o.loc[home, "H"]) + 0.50 * o.loc[home, "L3"]
            away_def_blend = 0.50 * (0.75 * d.loc[away, "S"] + 0.25 * d.loc[away, "A"]) + 0.50 * d.loc[away, "L3"]

            ap = (away_off_blend + home_def_blend) / 2.0
            hp = (home_off_blend + away_def_blend) / 2.0

            a_vol = 0.25 * abs(o.loc[away, "L3"] - o.loc[away, "S"])
            h_vol = 0.25 * abs(o.loc[home, "L3"] - o.loc[home, "S"])
            asd = round(float(np.clip(9.4 + a_vol + total_factor, 8.2, 12.8)), 1)
            hsd = round(float(np.clip(9.4 + h_vol + total_factor, 8.2, 12.8)), 1)

    if tr.get("pace") is not None and away in tr["pace"].index and home in tr["pace"].index:
        p = tr["pace"]
        a_pace = 0.50 * p.loc[away, "S"] + 0.50 * p.loc[away, "L3"]
        h_pace = 0.50 * p.loc[home, "S"] + 0.50 * p.loc[home, "L3"]
        pdlt = round(float(((a_pace + h_pace) / 2.0) - p["S"].mean()), 2)

    if tr.get("rz") is not None and tr.get("to") is not None:
        rz, to = tr["rz"], tr["to"]
        if away in rz.index and home in rz.index and away in to.index and home in to.index:
            ra = ((0.565 - rz.loc[away, "S"] / 100.0) * 3.5) + (-to.loc[away, "S"] * 0.75)
            rh = ((0.565 - rz.loc[home, "S"] / 100.0) * 3.5) + (-to.loc[home, "S"] * 0.75)

    return ok, round(ap, 1), round(hp, 1), asd, hsd, pdlt, round(ra, 2), round(rh, 2)

st.session_state.setdefault("gamelog", pd.DataFrame(columns=[
    "Date", "Matchup", "Home Spread", "Sim Spread", "Spread Edge",
    "Vegas Total", "Sim Total", "Total Edge", "Away Win %", "Home Win %",
    "Away Cover %", "Home Cover %", "Over %", "Under %", "Best Play", "Tier", "Hit %"
]))
st.session_state.setdefault("res", None)

c_t, c_s, c_r = st.columns([3.6, 1.1, 1.1])
c_t.title("🏈 Degen Edge Sim")
if c_s.button("📡 Sync", use_container_width=True):
    st.cache_data.clear()
    st.rerun()
if c_r.button("🔄 Reset", use_container_width=True):
    st.session_state.res = None
    st.rerun()

tab_sim, tab_log, tab_how = st.tabs(["🎯 Simulate", "📒 GameLog", "ℹ️ How It Works"])

with tab_sim:
    with st.spinner("Loading live stats, forecast & injury wire..."):
        tr = load_tr()
        inj_data = load_espn_injuries()

    c1, c2 = st.columns(2)
    away_t = c1.selectbox("Away Team", TEAMS, index=15)
    home_t = c2.selectbox("Home Team", TEAMS, index=18)

    # Game Date, Kickoff Time (in user's timezone), and User Timezone selector
    d1, d2, d3 = st.columns([1.2, 1.5, 1.1])
    user_tz_lbl = d3.selectbox("Your Timezone", list(USER_TIMEZONES.keys()), index=0)
    user_tz_str = USER_TIMEZONES[user_tz_lbl]
    now_user = datetime.now(ZoneInfo(user_tz_str))

    game_date = d1.date_input("Game Date", value=now_user.date())
    slot_labels = [s[0] for s in KICKOFF_SLOTS]
    slot_choice = d2.selectbox("Kickoff Window", slot_labels, index=0)
    default_ko = dict(KICKOFF_SLOTS)[slot_choice]
    kickoff_time = st.time_input("Exact Kickoff (Your Time)", value=default_ko, step=timedelta(minutes=5))

    c3, c4 = st.columns(2)
    h_sprd = c3.number_input("Home Team Spread", value=-3.0, step=0.5, format="%.1f")
    ou_tot = c4.number_input("Game Total (O/U)", value=47.5, step=0.5, format="%.1f")

    ok, a_pwr, h_pwr, a_sd, h_sd, pace_d, reg_a, reg_h = get_metrics(tr, away_t, home_t, ou_tot)

    a_sprd = -h_sprd
    a_veg = (ou_tot / 2.0) - (a_sprd / 2.0)
    h_veg = (ou_tot / 2.0) - (h_sprd / 2.0)

    if h_sprd < 0:
        fav_txt = f"Home Fav: {home_t} ({h_sprd:+.1f}) | Away Dog: {away_t} ({a_sprd:+.1f})"
    elif h_sprd > 0:
        fav_txt = f"Away Fav: {away_t} ({a_sprd:+.1f}) | Home Dog: {home_t} ({h_sprd:+.1f})"
    else:
        fav_txt = f"Pick'em (0.0) — {away_t} @ {home_t}"

    st.caption(f"📌 **{fav_txt}** · **85% Vegas / 15% Power (50/50 Szn+L3)** · {away_t} Pwr `{a_pwr}` (SD `{a_sd}`) | {home_t} Pwr `{h_pwr}` (SD `{h_sd}`) | Pace `{pace_d:+.2f}s`")
    if not ok:
        a_pwr, h_pwr = a_veg, h_veg

    # Fetch kickoff-specific weather for home stadium converted to user's timezone
    venue, ko_disp, w_rec_lbl, w_rec_why = load_kickoff_weather(
        home_t,
        game_date.strftime("%Y-%m-%d"),
        kickoff_time.strftime("%H:%M"),
        user_tz_str
    )
    s_rec_lbl, s_rec_why = get_script_rec(h_sprd, ou_tot, pace_d)

    w_map = {0.0: "Dome / Calm (0.0)", -1.0: "12–15 mph (-1.0)", -2.5: "16–20 mph (-2.5)", -4.5: "20+ mph / Snow (-4.5)"}
    s_map = {0.20: "Normal Script (+0.20)", 0.35: "Shootout (+0.35)", -0.15: "Run Heavy (-0.15)", -0.25: "Blowout (-0.25)"}

    # Row 1: Weather / Wind (with its live card right below) & Game Script (with its live card right below)
    w1, w2 = st.columns(2)
    with w1:
        wind = st.selectbox("Weather / Wind", list(w_map.keys()), format_func=lambda x: w_map[x])
        st.markdown(
            f"<div class='live-card'>"
            f"<div class='live-card-hdr'>🌤️ {venue}</div>"
            f"<small>🕒 {ko_disp}</small><br>"
            f"{w_rec_why}<br>"
            f"<span class='live-pick'>💡 Recommended: {w_rec_lbl}</span>"
            f"</div>",
            unsafe_allow_html=True
        )

    with w2:
        corr = st.selectbox("Game Script", list(s_map.keys()), format_func=lambda x: s_map[x])
        st.markdown(
            f"<div class='live-card'>"
            f"<div class='live-card-hdr'>📋 Game Script Breakdown</div>"
            f"{s_rec_why}<br>"
            f"<span class='live-pick'>💡 Recommended: {s_rec_lbl}</span>"
            f"</div>",
            unsafe_allow_html=True
        )

    # Row 2: Away Injury (with its live card right below) & Home Injury (with its live card right below)
    i1, i2 = st.columns(2)
    with i1:
        a_inj_lbl = st.selectbox(f"{away_t} Injury", INJ_LABELS, key="a_inj_sel")
        render_team_injury_box(away_t, inj_data)

    with i2:
        h_inj_lbl = st.selectbox(f"{home_t} Injury", INJ_LABELS, key="h_inj_sel")
        render_team_injury_box(home_t, inj_data)

    a_net_inj = INJ_OWN[a_inj_lbl] + INJ_OPP[h_inj_lbl]
    h_net_inj = INJ_OWN[h_inj_lbl] + INJ_OPP[a_inj_lbl]
    a_sd_eff = a_sd * INJ_SDM[a_inj_lbl]
    h_sd_eff = h_sd * INJ_SDM[h_inj_lbl]

    if st.button("🚀 Run 10,000 Simulations", type="primary", use_container_width=True):
        rng = np.random.default_rng()
        n_sims = 10000
        vw = 0.85
        am = max(3.0, vw * a_veg + (1 - vw) * a_pwr - pace_d * 0.225 + wind / 2.0 + reg_a + a_net_inj)
        hm = max(3.0, vw * h_veg + (1 - vw) * h_pwr - pace_d * 0.225 + wind / 2.0 + reg_h + h_net_inj)

        z1, z2 = rng.standard_normal(n_sims), rng.standard_normal(n_sims)
        z_away = corr * z1 + np.sqrt(max(0.0, 1.0 - corr**2)) * z2
        z_home = z1

        sa_reg = map_score_calibrated(am, a_sd_eff, z_away)
        sh_reg = map_score_calibrated(hm, h_sd_eff, z_home)

        sa = sa_reg.copy()
        sh = sh_reg.copy()
        ties = (sa_reg == sh_reg)
        if np.any(ties):
            ot_home_prob = 0.5 + np.clip((hm - am) * 0.015, -0.15, 0.15)
            ot_home_wins = rng.random(n_sims) < ot_home_prob
            ot_pts = np.where(rng.random(n_sims) < 0.65, 3, 6)
            sh = np.where(ties & ot_home_wins, sh + ot_pts, sh)
            sa = np.where(ties & (~ot_home_wins), sa + ot_pts, sa)

        away_win_pct = float(np.mean(sa > sh) * 100.0)
        home_win_pct = float(np.mean(sh > sa) * 100.0)

        mg = sh - sa
        tot = sa + sh
        hc = np.sum((mg + h_sprd) > 0)
        ac = np.sum((mg + h_sprd) < 0)
        ov = np.sum(tot > ou_tot)
        un = np.sum(tot < ou_tot)

        h_cov = hc / max(1, hc + ac) * 100
        a_cov = ac / max(1, hc + ac) * 100
        ov_p = ov / max(1, ov + un) * 100
        un_p = un / max(1, ov + un) * 100
        pa, ph = float(np.mean(sa)), float(np.mean(sh))
        sim_h_sprd = pa - ph

        bets = {
            f"{away_t} {a_sprd:+.1f}": a_cov,
            f"{home_t} {h_sprd:+.1f}": h_cov,
            f"Over {ou_tot}": ov_p,
            f"Under {ou_tot}": un_p
        }
        bb = max(bets, key=bets.get)
        bp = bets[bb]

        if bp >= 56.0:
            tr_lbl = "Tier 1 (56%+)"
            why = f"Strongest edge at **{bp:.1f}%** (clears 56.0% Tier 1 threshold and 52.4% break-even by +{bp-52.4:.1f}%)."
        elif bp >= 53.5:
            tr_lbl = "Tier 2 (53.5–55.9%)"
            why = f"Solid playable edge at **{bp:.1f}%** (beats 52.4% break-even by +{bp-52.4:.1f}%, just shy of Tier 1)."
        else:
            tr_lbl = "Tier 3 (<53.5% — Pass)"
            why = f"Top side is only **{bp:.1f}%** (below 53.5% playable threshold — low edge, recommend pass)."

        st.session_state.res = {
            "at": away_t, "ht": home_t, "as": a_sprd, "hs": h_sprd, "ou": ou_tot,
            "pa": pa, "ph": ph, "ps": sim_h_sprd, "pt": pa + ph,
            "aw": away_win_pct, "hw": home_win_pct,
            "aml": prob_to_american(away_win_pct), "hml": prob_to_american(home_win_pct),
            "ac": a_cov, "hc": h_cov, "ov": ov_p, "un": un_p,
            "bb": bb, "bp": bp, "tr": tr_lbl, "why": why
        }

    if st.session_state.res:
        r = st.session_state.res
        st.divider()
        m1, m2, m3 = st.columns(3)
        m1.metric("Proj Score", f"{r['pa']:.1f} - {r['ph']:.1f}")
        m2.metric("Model Home Line", f"{r['ps']:+.1f}", delta=f"{r['ps'] - r['hs']:+.1f} vs Vegas", delta_color="off")
        m3.metric("Model Total", f"{r['pt']:.1f}", delta=f"{r['pt'] - r['ou']:+.1f} vs Vegas", delta_color="off")

        st.write(f"**Win % (Fair ML):** {r['at']} **{r['aw']:.1f}%** (`{r['aml']}`) | {r['ht']} **{r['hw']:.1f}%** (`{r['hml']}`)")
        b1, b2 = st.columns(2)
        b1.info(f"**ATS Cover %**\n\n• {r['at']} ({r['as']:+.1f}): **{r['ac']:.1f}%**\n\n• {r['ht']} ({r['hs']:+.1f}): **{r['hc']:.1f}%**")
        b2.info(f"**Total %**\n\n• Over {r['ou']}: **{r['ov']:.1f}%**\n\n• Under {r['ou']}: **{r['un']:.1f}%**")

        st.markdown(f"### 🎯 Pick: **{r['bb']}** — **{r['bp']:.1f}%** (`{r['tr']}`)")
        st.progress(min(1.0, max(0.0, r['bp'] / 100.0)))
        st.caption(f"💡 **Why:** {r['why']}")

        if st.button("📝 Log Game", use_container_width=True):
            row = pd.DataFrame([{
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Matchup": f"{r['at']} @ {r['ht']}",
                "Home Spread": r["hs"],
                "Sim Spread": round(r["ps"], 1),
                "Spread Edge": round(r["ps"] - r["hs"], 1),
                "Vegas Total": r["ou"],
                "Sim Total": round(r["pt"], 1),
                "Total Edge": round(r["pt"] - r["ou"], 1),
                "Away Win %": round(r["aw"], 1),
                "Home Win %": round(r["hw"], 1),
                "Away Cover %": round(r["ac"], 1),
                "Home Cover %": round(r["hc"], 1),
                "Over %": round(r["ov"], 1),
                "Under %": round(r["un"], 1),
                "Best Play": r["bb"],
                "Tier": r["tr"],
                "Hit %": round(r["bp"], 1)
            }])
            st.session_state.gamelog = pd.concat([st.session_state.gamelog, row], ignore_index=True)
            st.success("Saved to GameLog!")

with tab_log:
    st.subheader("📒 Saved Simulations")
    if len(st.session_state.gamelog) > 0:
        st.dataframe(st.session_state.gamelog, use_container_width=True)
        st.download_button(
            "⬇️ Download GameLog CSV",
            st.session_state.gamelog.to_csv(index=False).encode("utf-8"),
            "nfl_gamelog.csv",
            "text/csv",
            use_container_width=True
        )
    else:
        st.info("No games logged yet. Run a simulation and tap **📝 Log Game**.")

with tab_how:
    st.markdown("""
    ### How Degen Edge Sim Works
    * **Kickoff-Specific Forecast:** Converts your selected date & kickoff time from your timezone to the home stadium's local timezone, checks indoor/dome status, and pulls the 3-hour game window forecast (temp, sustained wind, gusts, precipitation) to recommend the exact Wind dropdown tier.
    * **Home Spread Convention:** Negative (`-`) = Home team is favored. Positive (`+`) = Home team is the underdog.
    * **85/15 Market Blend (50/50 Form):** Anchors 85% to Vegas implied totals and 15% to a 50/50 blend of regressed Season (`75% Szn / 25% Venue`) and Last-3-Games TeamRankings efficiency.
    * **Right-Skewed NFL Score Calibration:** Shapes score draws with realistic right-skew and maps onto an expanded NFL key-number table (`16, 19, 21, 23, 27, 30, 34` included) with mean-drift correction.
    * **Smart Injury Routing:** Distinguishes already-priced-in injuries (`QB1 Out — Priced In`, `Def Starters Out — Priced In`) from unpriced late scratches, routing defensive adjustments to the opponent.
    * **Overtime Score Propagation:** Resolves regulation ties with simulated OT scores (`+3` FG / `+6` TD) that flow through Moneyline, ATS Cover %, and Over/Under %.
    * **Bet Tiers:** **Tier 1** (`56.0%+` Strong), **Tier 2** (`53.5%–55.9%` Playable), **Tier 3** (`<53.5%` Pass). Break-even at `-110` odds is `52.4%`.
    """)

