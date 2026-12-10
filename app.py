import streamlit as st
import pandas as pd
import numpy as np
import requests
from datetime import datetime
from io import StringIO

st.set_page_config(
    page_title="Degen Edge Sim",
    page_icon="🏈",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        /* Keep Streamlit's top bar clean without clipping our custom banner */
        header[data-testid="stHeader"] {
            background: transparent;
            height: 2.2rem;
        }
        .block-container {
            max-width: 480px;
            padding-top: 2.35rem;
            padding-bottom: 2rem;
            padding-left: 0.85rem;
            padding-right: 0.85rem;
        }
        /* Modern Glassmorphic Gradient Hero Banner (never cut off) */
        .app-banner {
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 55%, #0f291e 100%);
            border: 1px solid #334155;
            border-radius: 14px;
            padding: 13px 14px;
            margin-bottom: 0.75rem;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.35);
            display: flex;
            align-items: center;
            justify-content: space-between;
        }
        .banner-left {
            text-align: left;
        }
        .banner-title {
            font-size: 1.32rem;
            font-weight: 800;
            letter-spacing: -0.4px;
            color: #f8fafc;
            margin: 0;
            line-height: 1.15;
        }
        .banner-sub {
            font-size: 0.72rem;
            color: #94a3b8;
            margin-top: 3px;
        }
        .banner-pill {
            background: rgba(56, 189, 248, 0.14);
            border: 1px solid rgba(56, 189, 248, 0.38);
            color: #7dd3fc;
            font-size: 0.68rem;
            font-weight: 700;
            padding: 4px 8px;
            border-radius: 999px;
            white-space: nowrap;
        }
        /* Compact Section Headers */
        .sec-hdr {
            font-size: 0.71rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.85px;
            color: #38bdf8;
            margin-top: 0.65rem;
            margin-bottom: 0.3rem;
        }
        /* Team Stat Micro-Bar */
        .stat-pill {
            background-color: #0f172a;
            border: 1px solid #1e293b;
            border-radius: 7px;
            padding: 4px 6px;
            font-size: 0.71rem;
            color: #cbd5e1;
            text-align: center;
            margin-top: -8px;
            margin-bottom: 6px;
        }
        /* Spread Hint Pill */
        .line-hint {
            font-size: 0.70rem;
            color: #94a3b8;
            margin-top: -8px;
            margin-bottom: 6px;
        }
        .fav-tag {
            color: #4ade80;
            font-weight: 700;
        }
        .dog-tag {
            color: #fbbf24;
            font-weight: 700;
        }
        /* Compact Inline Recommendation Card */
        .inj-card {
            background-color: #0f172a;
            border: 1px solid #334155;
            border-left: 3px solid #f59e0b;
            border-radius: 8px;
            padding: 6px 9px;
            margin-top: -6px;
            margin-bottom: 8px;
            font-size: 0.74rem;
            line-height: 1.38;
            color: #e2e8f0;
        }
        .inj-card-clean {
            background-color: #0f172a;
            border: 1px solid #1e293b;
            border-left: 3px solid #22c55e;
            border-radius: 8px;
            padding: 5px 9px;
            margin-top: -6px;
            margin-bottom: 8px;
            font-size: 0.72rem;
            color: #94a3b8;
        }
        .env-card {
            background-color: #0f172a;
            border: 1px solid #334155;
            border-left: 3px solid #38bdf8;
            border-radius: 8px;
            padding: 6px 9px;
            margin-top: -6px;
            margin-bottom: 8px;
            font-size: 0.73rem;
            line-height: 1.36;
            color: #cbd5e1;
        }
        .env-rec-bar {
            color: #7dd3fc;
            font-size: 0.71rem;
            font-weight: 700;
            margin-bottom: 2px;
        }
        .inj-rec-bar {
            color: #fbbf24;
            font-size: 0.71rem;
            font-weight: 700;
            margin-bottom: 3px;
        }
        .status-out {
            color: #f87171;
            font-weight: 800;
        }
        .status-q {
            color: #fbbf24;
            font-weight: 700;
        }
        /* Projected Score Hero */
        .hero-score {
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            border: 1px solid #334155;
            border-radius: 12px;
            padding: 12px 10px;
            text-align: center;
            margin-bottom: 8px;
        }
        .hero-label {
            font-size: 0.68rem;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.7px;
        }
        .hero-value {
            font-size: 1.28rem;
            font-weight: 800;
            color: #ffffff;
            margin-top: 2px;
        }
        .hero-sub {
            font-size: 0.75rem;
            color: #38bdf8;
            margin-top: 2px;
            font-weight: 600;
        }
        /* Side-by-side Spread & Total Boxes */
        .metric-box {
            background-color: #0f172a;
            border: 1px solid #1e293b;
            border-radius: 10px;
            padding: 8px 6px;
            text-align: center;
            margin-bottom: 8px;
        }
        .metric-box-title {
            font-size: 0.67rem;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 3px;
        }
        .metric-box-row {
            font-size: 0.86rem;
            font-weight: 700;
            color: #f8fafc;
            line-height: 1.4;
        }
        /* High-Contrast Tier 1 - Tier 3 Pop Cards */
        .tier1-card {
            background: linear-gradient(135deg, #052e16 0%, #14532d 100%);
            border: 1.5px solid #22c55e;
            box-shadow: 0 0 15px rgba(34, 197, 94, 0.25);
            border-radius: 12px;
            padding: 11px 12px;
            margin-bottom: 9px;
        }
        .tier2-card {
            background: linear-gradient(135deg, #271a03 0%, #422006 100%);
            border: 1.5px solid #f59e0b;
            box-shadow: 0 0 12px rgba(245, 158, 11, 0.20);
            border-radius: 12px;
            padding: 11px 12px;
            margin-bottom: 9px;
        }
        .tier3-card {
            background-color: #0f172a;
            border: 1px solid #1e293b;
            border-radius: 12px;
            padding: 10px 12px;
            margin-bottom: 9px;
        }
        .tier-badge-1 {
            display: inline-block;
            background-color: #16a34a;
            color: #ffffff;
            font-size: 0.66rem;
            font-weight: 800;
            padding: 2px 8px;
            border-radius: 999px;
            letter-spacing: 0.5px;
            text-transform: uppercase;
        }
        .tier-badge-2 {
            display: inline-block;
            background-color: #d97706;
            color: #ffffff;
            font-size: 0.66rem;
            font-weight: 800;
            padding: 2px 8px;
            border-radius: 999px;
            letter-spacing: 0.5px;
            text-transform: uppercase;
        }
        .tier-badge-3 {
            display: inline-block;
            background-color: #334155;
            color: #cbd5e1;
            font-size: 0.66rem;
            font-weight: 700;
            padding: 2px 8px;
            border-radius: 999px;
            letter-spacing: 0.5px;
            text-transform: uppercase;
        }
        .pick-title {
            font-size: 1.04rem;
            font-weight: 800;
            color: #ffffff;
            margin-top: 4px;
            margin-bottom: 2px;
        }
        .pick-metrics {
            font-size: 0.75rem;
            color: #cbd5e1;
            margin-bottom: 5px;
        }
        .pick-why {
            font-size: 0.76rem;
            color: #f1f5f9;
            background-color: rgba(2, 6, 23, 0.55);
            border-radius: 7px;
            padding: 6px 8px;
            line-height: 1.38;
        }
        /* Tighten Streamlit widget vertical margins for fast zero-scroll mobile entry */
        div[data-testid="stSelectbox"], div[data-testid="stNumberInput"] {
            margin-bottom: -0.35rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Fixed 85% Market / 15% Power Rating blend in background
VEGAS_WEIGHT = 0.85

TEAMS = [
    "Arizona", "Atlanta", "Baltimore", "Buffalo", "Carolina", "Chicago",
    "Cincinnati", "Cleveland", "Dallas", "Denver", "Detroit", "Green Bay",
    "Houston", "Indianapolis", "Jacksonville", "Kansas City", "Las Vegas",
    "LA Chargers", "LA Rams", "Miami", "Minnesota", "New England",
    "New Orleans", "NY Giants", "NY Jets", "Philadelphia", "Pittsburgh",
    "San Francisco", "Seattle", "Tampa Bay", "Tennessee", "Washington",
]

ESPN_TEAM_MAP = {
    "Arizona": "Arizona Cardinals",
    "Atlanta": "Atlanta Falcons",
    "Baltimore": "Baltimore Ravens",
    "Buffalo": "Buffalo Bills",
    "Carolina": "Carolina Panthers",
    "Chicago": "Chicago Bears",
    "Cincinnati": "Cincinnati Bengals",
    "Cleveland": "Cleveland Browns",
    "Dallas": "Dallas Cowboys",
    "Denver": "Denver Broncos",
    "Detroit": "Detroit Lions",
    "Green Bay": "Green Bay Packers",
    "Houston": "Houston Texans",
    "Indianapolis": "Indianapolis Colts",
    "Jacksonville": "Jacksonville Jaguars",
    "Kansas City": "Kansas City Chiefs",
    "Las Vegas": "Las Vegas Raiders",
    "LA Chargers": "Los Angeles Chargers",
    "LA Rams": "Los Angeles Rams",
    "Miami": "Miami Dolphins",
    "Minnesota": "Minnesota Vikings",
    "New England": "New England Patriots",
    "New Orleans": "New Orleans Saints",
    "NY Giants": "New York Giants",
    "NY Jets": "New York Jets",
    "Philadelphia": "Philadelphia Eagles",
    "Pittsburgh": "Pittsburgh Steelers",
    "San Francisco": "San Francisco 49ers",
    "Seattle": "Seattle Seahawks",
    "Tampa Bay": "Tampa Bay Buccaneers",
    "Tennessee": "Tennessee Titans",
    "Washington": "Washington Commanders",
}

# Stadium roof classification & default coordinates for live Open-Meteo wind/precip lookup
TEAM_STADIUM_INFO = {
    "Arizona": {"stadium": "State Farm Stadium", "indoor": True, "lat": 33.5276, "lon": -112.2626},
    "Atlanta": {"stadium": "Mercedes-Benz Stadium", "indoor": True, "lat": 33.7554, "lon": -84.4010},
    "Baltimore": {"stadium": "M&T Bank Stadium", "indoor": False, "lat": 39.2780, "lon": -76.6227},
    "Buffalo": {"stadium": "Highmark Stadium", "indoor": False, "lat": 42.7738, "lon": -78.7870},
    "Carolina": {"stadium": "Bank of America Stadium", "indoor": False, "lat": 35.2258, "lon": -80.8528},
    "Chicago": {"stadium": "Soldier Field", "indoor": False, "lat": 41.8623, "lon": -87.6167},
    "Cincinnati": {"stadium": "Paycor Stadium", "indoor": False, "lat": 39.0955, "lon": -84.5161},
    "Cleveland": {"stadium": "Huntington Bank Field", "indoor": False, "lat": 41.5061, "lon": -81.6995},
    "Dallas": {"stadium": "AT&T Stadium", "indoor": True, "lat": 32.7473, "lon": -97.0945},
    "Denver": {"stadium": "Empower Field", "indoor": False, "lat": 39.7439, "lon": -105.0201},
    "Detroit": {"stadium": "Ford Field", "indoor": True, "lat": 42.3400, "lon": -83.0456},
    "Green Bay": {"stadium": "Lambeau Field", "indoor": False, "lat": 44.5013, "lon": -88.0622},
    "Houston": {"stadium": "NRG Stadium", "indoor": True, "lat": 29.6847, "lon": -95.4107},
    "Indianapolis": {"stadium": "Lucas Oil Stadium", "indoor": True, "lat": 39.7601, "lon": -86.1639},
    "Jacksonville": {"stadium": "EverBank Stadium", "indoor": False, "lat": 30.3239, "lon": -81.6373},
    "Kansas City": {"stadium": "GEHA Field at Arrowhead", "indoor": False, "lat": 39.0489, "lon": -94.4839},
    "Las Vegas": {"stadium": "Allegiant Stadium", "indoor": True, "lat": 36.0909, "lon": -115.1833},
    "LA Chargers": {"stadium": "SoFi Stadium", "indoor": True, "lat": 33.9535, "lon": -118.3392},
    "LA Rams": {"stadium": "SoFi Stadium", "indoor": True, "lat": 33.9535, "lon": -118.3392},
    "Miami": {"stadium": "Hard Rock Stadium", "indoor": False, "lat": 25.9580, "lon": -80.2389},
    "Minnesota": {"stadium": "U.S. Bank Stadium", "indoor": True, "lat": 44.9735, "lon": -93.2575},
    "New England": {"stadium": "Gillette Stadium", "indoor": False, "lat": 42.0909, "lon": -71.2643},
    "New Orleans": {"stadium": "Caesars Superdome", "indoor": True, "lat": 29.9511, "lon": -90.0812},
    "NY Giants": {"stadium": "MetLife Stadium", "indoor": False, "lat": 40.8135, "lon": -74.0745},
    "NY Jets": {"stadium": "MetLife Stadium", "indoor": False, "lat": 40.8135, "lon": -74.0745},
    "Philadelphia": {"stadium": "Lincoln Financial Field", "indoor": False, "lat": 39.9008, "lon": -75.1675},
    "Pittsburgh": {"stadium": "Acrisure Stadium", "indoor": False, "lat": 40.4468, "lon": -80.0158},
    "San Francisco": {"stadium": "Levi's Stadium", "indoor": False, "lat": 37.4033, "lon": -121.9694},
    "Seattle": {"stadium": "Lumen Field", "indoor": False, "lat": 47.5952, "lon": -122.3316},
    "Tampa Bay": {"stadium": "Raymond James Stadium", "indoor": False, "lat": 27.9759, "lon": -82.5033},
    "Tennessee": {"stadium": "Nissan Stadium", "indoor": False, "lat": 36.1665, "lon": -86.7713},
    "Washington": {"stadium": "Northwest Stadium", "indoor": False, "lat": 38.9076, "lon": -76.8645},
}

ACTIVE_INJURY_STATUSES = {"out", "doubtful", "questionable"}

INJURY_OPTIONS = {
    "No injuries (0.0) - Full active roster": {"pts": 0.0, "sd_mult": 1.00},
    "QB1 Out - Priced In (-1.5) - Line moved": {"pts": -1.5, "sd_mult": 1.15},
    "QB1 Out - Not Priced In (-4.5) - Late scratch": {"pts": -4.5, "sd_mult": 1.15},
    "Elite WR1 / RB1 Out (-1.5) - Top skill out": {"pts": -1.5, "sd_mult": 1.00},
    "Multiple Key Starters Out (-3.0) - 3+ starters": {"pts": -3.0, "sd_mult": 1.05},
    "Pass Rusher / CB1 Out (-1.0) - Defense starter": {"pts": -1.0, "sd_mult": 1.00},
}

WEATHER_OPTIONS = {
    "Dome / Calm (<10 mph) - Neutral": 0.0,
    "Breezy / Light Rain (10-15 mph) - Slight drag": -1.5,
    "Windy / Rain / Snow (15-20 mph) - Run/FG impact": -3.0,
    "Severe Wind / Blizzard (20+ mph) - Heavy drag": -5.0,
}

SCRIPT_OPTIONS = {
    "Normal Game Play (+0.20) - Balanced flow": 0.20,
    "Shootout (+0.35) - High pace / pass heavy": 0.35,
    "Run Heavy / Clock Control (-0.15) - Fewer drives": -0.15,
    "Blowout 10+ Spread (-0.25) - Garbage time": -0.25,
}

KEY_NUMBERS = np.array([
    0, 3, 6, 7, 10, 13, 14, 17, 20, 21, 23, 24, 27, 28, 30, 31, 34, 35, 37, 38, 41, 42, 45
])


@st.cache_data(ttl=3600)
def fetch_teamrankings_data():
    urls = {
        "off": "https://www.teamrankings.com/nfl/stat/points-per-game",
        "def": "https://www.teamrankings.com/nfl/stat/opponent-points-per-game",
        "pace": "https://www.teamrankings.com/nfl/stat/seconds-per-play",
        "rz": "https://www.teamrankings.com/nfl/stat/red-zone-scoring-pct",
        "to": "https://www.teamrankings.com/nfl/stat/turnover-margin-per-game",
    }
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    stats = {
        t: {"off": 22.0, "def": 22.0, "pace": 27.5, "rz": 0.565, "to": 0.0, "stdev": 10.5}
        for t in TEAMS
    }

    for key, url in urls.items():
        try:
            resp = requests.get(url, headers=headers, timeout=8)
            tables = pd.read_html(StringIO(resp.text))
            if not tables:
                continue
            df = tables[0]
            if df.shape[1] < 3:
                continue
            for _, row in df.iterrows():
                team_raw = str(row.iloc[1]).strip()
                if team_raw in stats:
                    val_str = str(row.iloc[2]).replace("%", "").replace("+", "").strip()
                    try:
                        val = float(val_str)
                        if key == "rz":
                            val = val / 100.0
                        stats[team_raw][key] = val
                    except ValueError:
                        pass
        except Exception:
            pass

    return stats


@st.cache_data(ttl=900)
def fetch_nfl_injuries():
    url = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries"
    try:
        resp = requests.get(url, timeout=8)
        resp.raise_for_status()
        data = resp.json()
    except Exception:
        return {}

    injuries_by_team = {}
    for team_entry in data.get("injuries", []):
        team_name = team_entry.get("displayName", "")
        players = []
        for item in team_entry.get("injuries", []):
            status = str(item.get("status", "")).strip()
            if status.lower() not in ACTIVE_INJURY_STATUSES:
                continue
            athlete = item.get("athlete", {})
            details = item.get("details", {})
            injury_type = details.get("type", "")

            players.append({
                "Player": athlete.get("displayName", "Unknown"),
                "Pos": athlete.get("position", {}).get("abbreviation", "-"),
                "Status": status,
                "Injury": injury_type if injury_type else "",
            })
        injuries_by_team[team_name] = players
    return injuries_by_team


@st.cache_data(ttl=1800)
def fetch_matchup_venue_and_weather(away_team: str, home_team: str):
    """Checks ESPN's live NFL scoreboard for actual venue (including international/neutral sites)
    and queries Open-Meteo for wind/precipitation if the venue is outdoors."""
    away_full = ESPN_TEAM_MAP.get(away_team, away_team)
    home_full = ESPN_TEAM_MAP.get(home_team, home_team)
    default_info = TEAM_STADIUM_INFO.get(
        home_team,
        {"stadium": f"{home_team} Home Venue", "indoor": False, "lat": 39.8, "lon": -98.5},
    )

    venue_name = default_info["stadium"]
    is_indoor = default_info["indoor"]
    city_label = home_team
    is_international = False

    try:
        sb_url = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard"
        resp = requests.get(sb_url, timeout=6)
        if resp.status_code == 200:
            sb_data = resp.json()
            for ev in sb_data.get("events", []):
                comps = ev.get("competitions", [])
                if not comps:
                    continue
                comp = comps[0]
                competitors = [c.get("team", {}).get("displayName", "") for c in comp.get("competitors", [])]
                if away_full in competitors and home_full in competitors:
                    venue = comp.get("venue", {})
                    if venue.get("fullName"):
                        venue_name = venue["fullName"]
                    if "indoor" in venue:
                        is_indoor = bool(venue["indoor"])
                    addr = venue.get("address", {})
                    city = addr.get("city", "")
                    country = addr.get("country", "USA")
                    if city:
                        city_label = f"{city}, {country}" if country and country not in ("USA", "United States") else city
                    if country and country not in ("USA", "United States"):
                        is_international = True
                    break
    except Exception:
        pass

    if is_indoor:
        site_note = f"{venue_name} (Indoor Dome)"
        if is_international:
            site_note += f" - {city_label}"
        return {
            "weather_opt": "Dome / Calm (<10 mph) - Neutral",
            "detail": site_note,
        }

    # Outdoor venue: pull current/upcoming wind & precipitation from Open-Meteo
    wind_mph = 6.0
    precip_mm = 0.0
    try:
        lat, lon = default_info["lat"], default_info["lon"]
        w_url = (
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
            f"&current=wind_speed_10m,precipitation&wind_speed_unit=mph"
        )
        w_resp = requests.get(w_url, timeout=6)
        if w_resp.status_code == 200:
            curr = w_resp.json().get("current", {})
            wind_mph = float(curr.get("wind_speed_10m", 6.0))
            precip_mm = float(curr.get("precipitation", 0.0))
    except Exception:
        pass

    intl_prefix = f"[Intl: {city_label}] " if is_international else ""
    if wind_mph >= 20.0:
        w_opt = "Severe Wind / Blizzard (20+ mph) - Heavy drag"
    elif wind_mph >= 15.0 or precip_mm >= 1.5:
        w_opt = "Windy / Rain / Snow (15-20 mph) - Run/FG impact"
    elif wind_mph >= 10.0 or precip_mm > 0.0:
        w_opt = "Breezy / Light Rain (10-15 mph) - Slight drag"
    else:
        w_opt = "Dome / Calm (<10 mph) - Neutral"

    precip_txt = f", {precip_mm:.1f}mm precip" if precip_mm > 0 else ""
    return {
        "weather_opt": w_opt,
        "detail": f"{intl_prefix}{venue_name} (Outdoor: ~{wind_mph:.0f} mph wind{precip_txt})",
    }


def evaluate_game_script_recommendation(away_team: str, home_team: str, a_st: dict, h_st: dict, home_spread: float, total_line: float):
    """Recommends Game Script preset based on spread size, combined Off/Def PPG, and pace."""
    avg_pace = (a_st["pace"] + h_st["pace"]) / 2.0
    combined_off = a_st["off"] + h_st["off"]
    combined_def = a_st["def"] + h_st["def"]

    if abs(home_spread) >= 10.0:
        fav = home_team if home_spread < 0 else away_team
        return (
            "Blowout 10+ Spread (-0.25) - Garbage time",
            f"{fav} is a {abs(home_spread):.1f}-pt favorite (high late-game clock-bleed / backup risk)",
        )
    if total_line >= 49.0 or (combined_off >= 48.0 and avg_pace <= 27.2):
        return (
            "Shootout (+0.35) - High pace / pass heavy",
            f"High combined Off ({combined_off:.1f} PPG) & fast {avg_pace:.1f}s pace",
        )
    if total_line <= 41.5 or (combined_def <= 40.0 and avg_pace >= 28.0):
        return (
            "Run Heavy / Clock Control (-0.15) - Fewer drives",
            f"Stout defenses ({combined_def:.1f} PPG allowed) & slower {avg_pace:.1f}s pace",
        )
    return (
        "Normal Game Play (+0.20) - Balanced flow",
        f"Balanced Off/Def ({combined_off:.1f} vs {combined_def:.1f} PPG) & {avg_pace:.1f}s pace",
    )


def evaluate_injury_recommendation(team_injuries: list):
    """Evaluates Out/Doubtful/Questionable players and returns the exact dropdown option + brief reason."""
    default_label = "No injuries (0.0) - Full active roster"
    if not team_injuries:
        return default_label, "No active injuries reported"

    out_or_doubtful = [
        p for p in team_injuries
        if p["Status"].lower() in ("out", "doubtful")
    ]
    questionable = [
        p for p in team_injuries
        if p["Status"].lower() == "questionable"
    ]

    qb_out = [p for p in out_or_doubtful if p["Pos"] == "QB"]
    qb_q = [p for p in questionable if p["Pos"] == "QB"]
    skill_out = [p for p in out_or_doubtful if p["Pos"] in ("WR", "RB", "TE")]
    def_out = [p for p in out_or_doubtful if p["Pos"] in ("DE", "EDGE", "LB", "CB", "S", "DT")]

    if qb_out:
        names = ", ".join(p["Player"] for p in qb_out)
        return (
            "QB1 Out - Priced In (-1.5) - Line moved",
            f"QB {qb_out[0]['Status']} ({names}) - use -4.5 only if late scratch",
        )
    if qb_q:
        names = ", ".join(p["Player"] for p in qb_q)
        return (
            "QB1 Out - Priced In (-1.5) - Line moved",
            f"QB Questionable ({names}) - keep 0.0 if confirmed playing",
        )
    if len(out_or_doubtful) >= 3:
        return (
            "Multiple Key Starters Out (-3.0) - 3+ starters",
            f"{len(out_or_doubtful)} players listed Out/Doubtful",
        )
    if skill_out:
        names = ", ".join(f"{p['Player']} ({p['Pos']})" for p in skill_out[:2])
        return (
            "Elite WR1 / RB1 Out (-1.5) - Top skill out",
            f"Key skill player Out/Doubtful: {names}",
        )
    if def_out:
        names = ", ".join(f"{p['Player']} ({p['Pos']})" for p in def_out[:2])
        return (
            "Pass Rusher / CB1 Out (-1.0) - Defense starter",
            f"Defensive starter Out/Doubtful: {names}",
        )

    return (
        default_label,
        f"{len(questionable)} Questionable only (monitor pregame)",
    )


def render_inline_team_injuries(team_name: str, team_injuries: list, rec_label: str, reason: str):
    """Renders compact recommendation + Out/Doubtful/Questionable list directly below the dropdown."""
    if not team_injuries:
        st.markdown(
            f"<div class='inj-card-clean'>✅ <b>{team_name}:</b> No Out, Doubtful, or Questionable players &rarr; Keep <b>No injuries (0.0)</b></div>",
            unsafe_allow_html=True,
        )
        return

    formatted_players = []
    for p in team_injuries:
        st_lower = p["Status"].lower()
        tag_class = "status-out" if st_lower in ("out", "doubtful") else "status-q"
        short_st = "OUT" if st_lower == "out" else ("DBT" if st_lower == "doubtful" else "Q")
        inj_note = f" ({p['Injury']})" if p["Injury"] else ""
        formatted_players.append(
            f"<span class='{tag_class}'>[{short_st}]</span> <b>{p['Player']}</b> {p['Pos']}{inj_note}"
        )

    short_rec = rec_label.split(" - ")[0]
    players_inline = " &nbsp;&bull;&nbsp; ".join(formatted_players)
    st.markdown(
        f"<div class='inj-card'>"
        f"<div class='inj-rec-bar'>💡 Recommended: {short_rec} ({reason})</div>"
        f"{players_inline}"
        f"</div>",
        unsafe_allow_html=True,
    )


def snap_to_key_number(scores: np.ndarray) -> np.ndarray:
    diffs = np.abs(scores[:, None] - KEY_NUMBERS[None, :])
    nearest_idx = np.argmin(diffs, axis=1)
    snapped = KEY_NUMBERS[nearest_idx]
    return np.where(diffs[np.arange(len(scores)), nearest_idx] <= 1.15, snapped, np.round(scores))


def run_simulation(
    away_stats,
    home_stats,
    home_spread,
    total_line,
    weather_adj,
    corr,
    away_inj_cfg,
    home_inj_cfg,
    n_sims=10000,
):
    away_spread = -home_spread

    vegas_away = (total_line / 2.0) - (away_spread / 2.0)
    vegas_home = (total_line / 2.0) - (home_spread / 2.0)

    pwr_away = (away_stats["off"] + home_stats["def"]) / 2.0
    pwr_home = ((home_stats["off"] + away_stats["def"]) / 2.0) + 1.5

    avg_pace = (away_stats["pace"] + home_stats["pace"]) / 2.0
    pace_factor = 27.5 / max(avg_pace, 22.0)

    away_rz_to = ((0.565 - away_stats["rz"]) * 3.5) + ((-away_stats["to"]) * 0.75)
    home_rz_to = ((0.565 - home_stats["rz"]) * 3.5) + ((-home_stats["to"]) * 0.75)

    mean_away = (
        (VEGAS_WEIGHT * vegas_away)
        + ((1.0 - VEGAS_WEIGHT) * pwr_away * pace_factor)
        + away_rz_to
        + (weather_adj / 2.0)
        + away_inj_cfg["pts"]
    )
    mean_home = (
        (VEGAS_WEIGHT * vegas_home)
        + ((1.0 - VEGAS_WEIGHT) * pwr_home * pace_factor)
        + home_rz_to
        + (weather_adj / 2.0)
        + home_inj_cfg["pts"]
    )

    std_away = away_stats["stdev"] * away_inj_cfg["sd_mult"]
    std_home = home_stats["stdev"] * home_inj_cfg["sd_mult"]

    cov = np.array([
        [std_away ** 2, corr * std_away * std_home],
        [corr * std_away * std_home, std_home ** 2],
    ])
    rng = np.random.default_rng()
    draws = rng.multivariate_normal([mean_away, mean_home], cov, size=n_sims)

    away_scores = snap_to_key_number(np.clip(draws[:, 0], 0, 70))
    home_scores = snap_to_key_number(np.clip(draws[:, 1], 0, 70))

    margins = home_scores - away_scores
    totals = away_scores + home_scores

    home_cover = np.mean((margins + home_spread) > 0) * 100
    away_cover = np.mean((-margins + away_spread) > 0) * 100

    over_prob = np.mean(totals > total_line) * 100
    under_prob = np.mean(totals < total_line) * 100

    ties = np.mean(margins == 0) * 100
    home_ml = (np.mean(margins > 0) * 100) + (ties / 2.0)
    away_ml = (np.mean(margins < 0) * 100) + (ties / 2.0)

    return {
        "proj_away": float(np.mean(away_scores)),
        "proj_home": float(np.mean(home_scores)),
        "proj_total": float(np.mean(totals)),
        "proj_margin": float(np.mean(margins)),
        "away_cover": float(away_cover),
        "home_cover": float(home_cover),
        "over_prob": float(over_prob),
        "under_prob": float(under_prob),
        "away_ml": float(away_ml),
        "home_ml": float(home_ml),
    }


def prob_to_american_odds(prob_pct: float) -> str:
    p = np.clip(prob_pct / 100.0, 0.01, 0.99)
    if p >= 0.5:
        odds = -round((p / (1.0 - p)) * 100)
        return f"{odds}"
    odds = round(((1.0 - p) / p) * 100)
    return f"+{odds}"


def get_tier_info(prob_pct: float):
    if prob_pct >= 56.0:
        return "Tier 1 - Strong Play", "tier1-card", "tier-badge-1", "🔥"
    if prob_pct >= 53.5:
        return "Tier 2 - Value Edge", "tier2-card", "tier-badge-2", "⚡"
    return "Tier 3 - Lean / Pass", "tier3-card", "tier-badge-3", "➖"


def build_pick_why(
    market_type: str,
    res: dict,
    meta: dict,
    a_st: dict,
    h_st: dict,
    weather_adj: float,
    away_inj_pts: float,
    home_inj_pts: float,
) -> str:
    reasons = []
    proj_margin_home = res["proj_margin"]
    home_spread = meta["home_spread"]
    away_spread = -home_spread

    if market_type == "away_spread":
        proj_away_margin = -proj_margin_home
        cover_cushion = proj_away_margin + away_spread
        reasons.append(
            f"Model projects <b>{meta['away']}</b> at <b>{proj_away_margin:+.1f}</b> vs. spread <b>{away_spread:+.1f}</b> ({cover_cushion:+.1f} pt cover cushion)."
        )
        if a_st["off"] > h_st["def"]:
            reasons.append(
                f"{meta['away']} offense ({a_st['off']:.1f} PPG) holds an efficiency edge over {meta['home']} defense ({h_st['def']:.1f} PPG allowed)."
            )
        if home_inj_pts < away_inj_pts:
            reasons.append(
                f"{meta['home']} carries a heavier injury deduction ({home_inj_pts:+.1f} pts vs {away_inj_pts:+.1f} pts)."
            )
        elif away_inj_pts < 0:
            reasons.append(
                f"Simulations absorb {meta['away']}'s {away_inj_pts:+.1f} pt injury hit and still clear the number."
            )

    elif market_type == "home_spread":
        cover_cushion = proj_margin_home + home_spread
        reasons.append(
            f"Model projects <b>{meta['home']}</b> by <b>{proj_margin_home:+.1f}</b> vs. spread <b>{home_spread:+.1f}</b> ({cover_cushion:+.1f} pt cover cushion + home field)."
        )
        if h_st["off"] > a_st["def"]:
            reasons.append(
                f"{meta['home']} offense ({h_st['off']:.1f} PPG) outpaces {meta['away']} defense ({a_st['def']:.1f} PPG allowed)."
            )
        if away_inj_pts < home_inj_pts:
            reasons.append(
                f"{meta['away']} is penalized {away_inj_pts:+.1f} pts for injuries compared to {home_inj_pts:+.1f} pts for {meta['home']}."
            )
        elif home_inj_pts < 0:
            reasons.append(
                f"Simulations absorb {meta['home']}'s {home_inj_pts:+.1f} pt injury hit and still cover."
            )

    elif market_type == "over":
        diff = res["proj_total"] - meta["total_line"]
        avg_pace = (a_st["pace"] + h_st["pace"]) / 2.0
        reasons.append(
            f"Simulated score averages <b>{res['proj_total']:.1f}</b>, clearing the <b>{meta['total_line']}</b> total by <b>{diff:+.1f} pts</b>."
        )
        if avg_pace < 27.5:
            reasons.append(
                f"Fast combined tempo ({avg_pace:.1f} sec/play vs 27.5 NFL avg) creates extra scoring drives."
            )
        if (a_st["off"] + h_st["off"]) > (a_st["def"] + h_st["def"]):
            reasons.append(
                f"Combined offensive firepower ({a_st['off'] + h_st['off']:.1f} PPG) outweighs defensive resistance."
            )

    elif market_type == "under":
        diff = meta["total_line"] - res["proj_total"]
        avg_pace = (a_st["pace"] + h_st["pace"]) / 2.0
        reasons.append(
            f"Simulated score averages <b>{res['proj_total']:.1f}</b>, landing <b>{diff:.1f} pts</b> below the <b>{meta['total_line']}</b> line."
        )
        if weather_adj < 0:
            reasons.append(
                f"Weather drag ({weather_adj:+.1f} pts) suppresses passing efficiency and long field goals."
            )
        if (away_inj_pts + home_inj_pts) < 0:
            reasons.append(
                f"Combined injury deductions ({away_inj_pts + home_inj_pts:+.1f} pts) trim expected offensive output."
            )
        if avg_pace >= 27.5:
            reasons.append(
                f"Deliberate combined pace ({avg_pace:.1f} sec/play) limits total possessions."
            )

    return " ".join(reasons[:2])


if "game_log" not in st.session_state:
    st.session_state.game_log = pd.DataFrame(
        columns=[
            "Date",
            "Matchup",
            "Home Spread",
            "Total",
            "Proj Score",
            "Top Pick",
            "Win %",
            "Confidence Tier",
            "Actual Score",
            "Result",
        ]
    )

# Clean, Unclipped Top Banner
st.markdown(
    """
    <div class="app-banner">
        <div class="banner-left">
            <div class="banner-title">🏈 Degen Edge Sim</div>
            <div class="banner-sub">10,000-Trial NFL Monte Carlo Engine</div>
        </div>
        <div class="banner-pill">85/15 Sharp Model</div>
    </div>
    """,
    unsafe_allow_html=True,
)

team_stats = fetch_teamrankings_data()
injuries_data = fetch_nfl_injuries()

tab_sim, tab_log, tab_info = st.tabs(["🎲 Simulate", "📒 GameLog", "ℹ️ Info"])

with tab_sim:
    # 1. Matchup Selection (Compact 2-Column)
    st.markdown("<div class='sec-hdr'>1. Matchup</div>", unsafe_allow_html=True)
    col_a, col_h = st.columns(2)
    with col_a:
        away_team = st.selectbox("✈️ Away Team", TEAMS, index=TEAMS.index("Kansas City"))
        a_st = team_stats[away_team]
        st.markdown(
            f"<div class='stat-pill'>Off <b>{a_st['off']:.1f}</b> | Def <b>{a_st['def']:.1f}</b> | SD <b>{a_st['stdev']:.1f}</b></div>",
            unsafe_allow_html=True,
        )
    with col_h:
        home_team = st.selectbox("🏠 Home Team", TEAMS, index=TEAMS.index("Buffalo"))
        h_st = team_stats[home_team]
        st.markdown(
            f"<div class='stat-pill'>Off <b>{h_st['off']:.1f}</b> | Def <b>{h_st['def']:.1f}</b> | SD <b>{h_st['stdev']:.1f}</b></div>",
            unsafe_allow_html=True,
        )

    # 2. Home Team Spread & Total (Compact 2-Column with brief Favorite/Underdog cue)
    st.markdown("<div class='sec-hdr'>2. Vegas Lines</div>", unsafe_allow_html=True)
    m1, m2 = st.columns(2)
    with m1:
        home_spread = st.number_input(
            f"🏠 {home_team} Spread",
            min_value=-30.0,
            max_value=30.0,
            value=-2.5,
            step=0.5,
        )
        if home_spread < 0:
            role_txt = f"<span class='fav-tag'>(-) Favorite</span> | {away_team} {-home_spread:+.1f}"
        elif home_spread > 0:
            role_txt = f"<span class='dog-tag'>(+) Underdog</span> | {away_team} {-home_spread:+.1f}"
        else:
            role_txt = "Pick'em (0.0)"
        st.markdown(f"<div class='line-hint'>{role_txt}</div>", unsafe_allow_html=True)
    with m2:
        total_line = st.number_input(
            "Over / Under",
            min_value=25.0,
            max_value=75.0,
            value=48.5,
            step=0.5,
        )
        st.markdown("<div class='line-hint'>Combined game total</div>", unsafe_allow_html=True)

    # 3. Injuries & Inline Recommendations (Compact 2-Column)
    st.markdown("<div class='sec-hdr'>3. Injuries & Recommendations</div>", unsafe_allow_html=True)

    away_full = ESPN_TEAM_MAP.get(away_team, away_team)
    home_full = ESPN_TEAM_MAP.get(home_team, home_team)
    away_inj_list = injuries_data.get(away_full, [])
    home_inj_list = injuries_data.get(home_full, [])

    rec_away_inj, away_reason = evaluate_injury_recommendation(away_inj_list)
    rec_home_inj, home_reason = evaluate_injury_recommendation(home_inj_list)
    inj_keys = list(INJURY_OPTIONS.keys())

    ic1, ic2 = st.columns(2)
    with ic1:
        away_inj_label = st.selectbox(
            f"✈️ {away_team} Injury",
            inj_keys,
            index=inj_keys.index(rec_away_inj) if rec_away_inj in inj_keys else 0,
            key=f"inj_away_{away_team}",
        )
        render_inline_team_injuries(away_team, away_inj_list, rec_away_inj, away_reason)
    with ic2:
        home_inj_label = st.selectbox(
            f"🏠 {home_team} Injury",
            inj_keys,
            index=inj_keys.index(rec_home_inj) if rec_home_inj in inj_keys else 0,
            key=f"inj_home_{home_team}",
        )
        render_inline_team_injuries(home_team, home_inj_list, rec_home_inj, home_reason)

    # 4. Weather & Game Script with Live Venue/Dome/Weather & Off/Def Recommendations
    st.markdown("<div class='sec-hdr'>4. Environment & Script</div>", unsafe_allow_html=True)

    venue_weather = fetch_matchup_venue_and_weather(away_team, home_team)
    rec_weather_opt = venue_weather["weather_opt"]
    rec_script_opt, script_reason = evaluate_game_script_recommendation(
        away_team, home_team, a_st, h_st, home_spread, total_line
    )

    weather_keys = list(WEATHER_OPTIONS.keys())
    script_keys = list(SCRIPT_OPTIONS.keys())

    e1, e2 = st.columns(2)
    with e1:
        weather_label = st.selectbox(
            "🌤️ Weather",
            weather_keys,
            index=weather_keys.index(rec_weather_opt) if rec_weather_opt in weather_keys else 0,
            key=f"wx_{away_team}_{home_team}",
        )
        short_wx_rec = rec_weather_opt.split(" - ")[0]
        st.markdown(
            f"<div class='env-card'>"
            f"<div class='env-rec-bar'>💡 Pick: {short_wx_rec}</div>"
            f"{venue_weather['detail']}"
            f"</div>",
            unsafe_allow_html=True,
        )
    with e2:
        script_label = st.selectbox(
            "📈 Game Script",
            script_keys,
            index=script_keys.index(rec_script_opt) if rec_script_opt in script_keys else 0,
            key=f"sc_{away_team}_{home_team}_{home_spread}_{total_line}",
        )
        short_sc_rec = rec_script_opt.split(" - ")[0]
        st.markdown(
            f"<div class='env-card'>"
            f"<div class='env-rec-bar'>💡 Pick: {short_sc_rec}</div>"
            f"{script_reason}"
            f"</div>",
            unsafe_allow_html=True,
        )

    st.write("")
    if st.button("🚀 Run 10,000 Simulations", type="primary", use_container_width=True):
        w_adj = WEATHER_OPTIONS[weather_label]
        c_val = SCRIPT_OPTIONS[script_label]
        a_inj_cfg = INJURY_OPTIONS[away_inj_label]
        h_inj_cfg = INJURY_OPTIONS[home_inj_label]

        res = run_simulation(
            away_stats=a_st,
            home_stats=h_st,
            home_spread=home_spread,
            total_line=total_line,
            weather_adj=w_adj,
            corr=c_val,
            away_inj_cfg=a_inj_cfg,
            home_inj_cfg=h_inj_cfg,
        )
        st.session_state.last_sim = res
        st.session_state.last_meta = {
            "away": away_team,
            "home": home_team,
            "home_spread": home_spread,
            "total_line": total_line,
            "a_st": a_st,
            "h_st": h_st,
            "weather_adj": w_adj,
            "away_inj_pts": a_inj_cfg["pts"],
            "home_inj_pts": h_inj_cfg["pts"],
        }

    # ==========================================
    # SIMULATION OUTPUTS & TIER 1-3 PICKS
    # ==========================================
    if "last_sim" in st.session_state:
        res = st.session_state.last_sim
        meta = st.session_state.last_meta
        h_sp = meta["home_spread"]
        a_sp = -h_sp

        st.markdown("<div class='sec-hdr'>5. Model Projection</div>", unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class="hero-score">
                <div class="hero-label">Projected Final Score</div>
                <div class="hero-value">{meta['away']} {res['proj_away']:.1f}  -  {meta['home']} {res['proj_home']:.1f}</div>
                <div class="hero-sub">Proj Total: {res['proj_total']:.1f} ({res['proj_total'] - meta['total_line']:+.1f} vs O/U)</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        r1, r2 = st.columns(2)
        with r1:
            st.markdown(
                f"""
                <div class="metric-box">
                    <div class="metric-box-title">Spread Cover %</div>
                    <div class="metric-box-row">{meta['away']} ({a_sp:+.1f}): {res['away_cover']:.1f}%</div>
                    <div class="metric-box-row">{meta['home']} ({h_sp:+.1f}): {res['home_cover']:.1f}%</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with r2:
            st.markdown(
                f"""
                <div class="metric-box">
                    <div class="metric-box-title">Game Total ({meta['total_line']})</div>
                    <div class="metric-box-row">Over: {res['over_prob']:.1f}%</div>
                    <div class="metric-box-row">Under: {res['under_prob']:.1f}%</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown(
            f"<div class='stat-pill'>"
            f"<b>ML Win %:</b> {meta['away']} <b>{res['away_ml']:.1f}%</b> ({prob_to_american_odds(res['away_ml'])}) &nbsp;|&nbsp; "
            f"{meta['home']} <b>{res['home_ml']:.1f}%</b> ({prob_to_american_odds(res['home_ml'])})"
            f"</div>",
            unsafe_allow_html=True,
        )

        st.markdown("<div class='sec-hdr'>6. Recommended Picks & Why</div>", unsafe_allow_html=True)

        candidates = [
            {
                "type": "home_spread",
                "label": f"{meta['home']} {h_sp:+.1f}",
                "prob": res["home_cover"],
            },
            {
                "type": "away_spread",
                "label": f"{meta['away']} {a_sp:+.1f}",
                "prob": res["away_cover"],
            },
            {
                "type": "over",
                "label": f"Over {meta['total_line']}",
                "prob": res["over_prob"],
            },
            {
                "type": "under",
                "label": f"Under {meta['total_line']}",
                "prob": res["under_prob"],
            },
        ]
        ranked_picks = sorted(candidates, key=lambda x: x["prob"], reverse=True)

        for item in ranked_picks:
            tier_label, card_cls, badge_cls, icon = get_tier_info(item["prob"])
            edge_vs_be = item["prob"] - 52.4
            why_text = build_pick_why(
                market_type=item["type"],
                res=res,
                meta=meta,
                a_st=meta["a_st"],
                h_st=meta["h_st"],
                weather_adj=meta["weather_adj"],
                away_inj_pts=meta["away_inj_pts"],
                home_inj_pts=meta["home_inj_pts"],
            )
            st.markdown(
                f"""
                <div class="{card_cls}">
                    <span class="{badge_cls}">{icon} {tier_label}</span>
                    <div class="pick-title">{item['label']} - {item['prob']:.1f}% Win Rate</div>
                    <div class="pick-metrics">Edge vs. -110 Break-Even (52.4%): <b>{edge_vs_be:+.1f}%</b></div>
                    <div class="pick-why"><b>WHY:</b> {why_text}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        chart_df = pd.DataFrame({
            "Market": [c["label"] for c in ranked_picks],
            "Win %": [c["prob"] for c in ranked_picks],
        }).set_index("Market")
        st.bar_chart(chart_df, height=190)
        st.caption("52.4% Break-Even | 53.5% Tier 2 | 56.0%+ Tier 1")

        top_pick = ranked_picks[0]
        top_tier_label = get_tier_info(top_pick["prob"])[0]
        if st.button(f"➕ Log Top Pick ({top_pick['label']}) to GameLog", use_container_width=True):
            new_row = pd.DataFrame([{
                "Date": datetime.now().strftime("%Y-%m-%d"),
                "Matchup": f"{meta['away']} @ {meta['home']}",
                "Home Spread": f"{meta['home']} {h_sp:+.1f}",
                "Total": meta["total_line"],
                "Proj Score": f"{res['proj_away']:.1f}-{res['proj_home']:.1f}",
                "Top Pick": top_pick["label"],
                "Win %": round(top_pick["prob"], 1),
                "Confidence Tier": top_tier_label,
                "Actual Score": "",
                "Result": "PENDING",
            }])
            st.session_state.game_log = pd.concat([st.session_state.game_log, new_row], ignore_index=True)
            st.success(f"Logged **{top_pick['label']}** ({top_tier_label})!")

with tab_log:
    st.markdown("<div class='sec-hdr'>Saved Picks & Results</div>", unsafe_allow_html=True)
    edited_df = st.data_editor(
        st.session_state.game_log,
        num_rows="dynamic",
        use_container_width=True,
        key="gamelog_editor",
    )
    st.session_state.game_log = edited_df

    csv_data = edited_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download GameLog CSV",
        data=csv_data,
        file_name=f"degen_edge_gamelog_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv",
        use_container_width=True,
    )

with tab_info:
    st.markdown("<div class='sec-hdr'>How Degen Edge Sim Works</div>", unsafe_allow_html=True)
    st.markdown(
        """
        - **Home Spread Convention:** Enter the **Home Team** point spread (`-` = Home Favorite, `+` = Home Underdog). Away spread flips automatically.
        - **Fixed 85/15 Model Blend:** Runs 85% Vegas implied scores blended with 15% TeamRankings offensive/defensive efficiency, pace, red-zone TD %, and turnover margin in the background.
        - **Automatic Injury & QB Variance:** Selecting a QB1 Out option automatically applies both the point adjustment (`-1.5` or `-4.5`) and the `+15%` backup QB standard deviation bump.
        - **Confidence Tiers:**
            - **🔥 Tier 1 (56.0%+):** Strong Play (+3.6% edge over -110 break-even).
            - **⚡ Tier 2 (53.5%-55.9%):** Value Edge.
            - **➖ Tier 3 (<53.5%):** Lean / Pass.
        """
    )
