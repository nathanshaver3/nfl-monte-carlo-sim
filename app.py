import streamlit as st
import numpy as np
import pandas as pd
import requests
from io import StringIO
from datetime import datetime

st.set_page_config(page_title="Degen Edge Sim", page_icon="🏈", layout="centered")

VEGAS_WEIGHT = 0.85

TEAMS = [
    "Arizona", "Atlanta", "Baltimore", "Buffalo", "Carolina", "Chicago",
    "Cincinnati", "Cleveland", "Dallas", "Denver", "Detroit", "Green Bay",
    "Houston", "Indianapolis", "Jacksonville", "Kansas City", "Las Vegas",
    "LA Chargers", "LA Rams", "Miami", "Minnesota", "New England",
    "New Orleans", "NY Giants", "NY Jets", "Philadelphia", "Pittsburgh",
    "San Francisco", "Seattle", "Tampa Bay", "Tennessee", "Washington"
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

STADIUMS = {
    "Arizona": ("State Farm Stadium", True, 33.5276, -112.2626),
    "Atlanta": ("Mercedes-Benz Stadium", True, 33.7553, -84.4006),
    "Baltimore": ("M&T Bank Stadium", False, 39.2780, -76.6227),
    "Buffalo": ("Highmark Stadium", False, 42.7738, -78.7870),
    "Carolina": ("Bank of America Stadium", False, 35.2258, -80.8528),
    "Chicago": ("Soldier Field", False, 41.8623, -87.6167),
    "Cincinnati": ("Paycor Stadium", False, 39.0955, -84.5161),
    "Cleveland": ("Huntington Bank Field", False, 41.5061, -81.6995),
    "Dallas": ("AT&T Stadium", True, 32.7473, -97.0945),
    "Denver": ("Empower Field at Mile High", False, 39.7439, -105.0201),
    "Detroit": ("Ford Field", True, 42.3400, -83.0456),
    "Green Bay": ("Lambeau Field", False, 44.5013, -88.0622),
    "Houston": ("NRG Stadium", True, 29.6847, -95.4107),
    "Indianapolis": ("Lucas Oil Stadium", True, 39.7601, -86.1639),
    "Jacksonville": ("EverBank Stadium", False, 30.3239, -81.6373),
    "Kansas City": ("GEHA Field at Arrowhead", False, 39.0489, -94.4839),
    "Las Vegas": ("Allegiant Stadium", True, 36.0909, -115.1833),
    "LA Chargers": ("SoFi Stadium", True, 33.9535, -118.3392),
    "LA Rams": ("SoFi Stadium", True, 33.9535, -118.3392),
    "Miami": ("Hard Rock Stadium", False, 25.9580, -80.2389),
    "Minnesota": ("U.S. Bank Stadium", True, 44.9735, -93.2575),
    "New England": ("Gillette Stadium", False, 42.0909, -71.2643),
    "New Orleans": ("Caesars Superdome", True, 29.9511, -90.0812),
    "NY Giants": ("MetLife Stadium", False, 40.8128, -74.0742),
    "NY Jets": ("MetLife Stadium", False, 40.8128, -74.0742),
    "Philadelphia": ("Lincoln Financial Field", False, 39.9008, -75.1675),
    "Pittsburgh": ("Acrisure Stadium", False, 40.4468, -80.0158),
    "San Francisco": ("Levi's Stadium", False, 37.4033, -121.9694),
    "Seattle": ("Lumen Field", False, 47.5952, -122.3316),
    "Tampa Bay": ("Raymond James Stadium", False, 27.9759, -82.5033),
    "Tennessee": ("Nissan Stadium", False, 36.1665, -86.7713),
    "Washington": ("Northwest Stadium", False, 38.9076, -76.8645),
}

INTL_SITES = {
    "london": ("London, UK", False, 51.5560, -0.2795),
    "tottenham": ("Tottenham Hotspur Stadium (London)", False, 51.6042, -0.0662),
    "wembley": ("Wembley Stadium (London)", False, 51.5560, -0.2795),
    "munich": ("Allianz Arena (Munich)", False, 48.2188, 11.6247),
    "frankfurt": ("Deutsche Bank Park (Frankfurt)", False, 50.0686, 8.6455),
    "berlin": ("Olympiastadion (Berlin)", False, 52.5147, 13.2395),
    "madrid": ("Santiago Bernabeu (Madrid)", True, 40.4530, -3.6883),
    "sao paulo": ("Neo Quimica Arena (Sao Paulo)", False, -23.5453, -46.4742),
    "mexico": ("Estadio Azteca (Mexico City)", False, 19.3029, -99.1505),
    "dublin": ("Croke Park (Dublin)", False, 53.3607, -6.2512),
}

S_UP = np.array([0, 2, 3, 6, 7, 9, 10, 12, 13, 14, 16, 17, 19, 20, 21, 23, 24, 26, 27, 28, 30, 31, 33, 34, 35, 37, 38, 41, 42, 45, 48, 51, 999], dtype=float)
S_VAL = np.array([0, 2, 3, 6, 7, 9, 10, 12, 13, 14, 16, 17, 19, 20, 21, 23, 24, 26, 27, 28, 30, 31, 33, 34, 35, 37, 38, 41, 42, 45, 48, 51, 55])

def map_score(x):
    return S_VAL[np.clip(np.searchsorted(S_UP, x, side="left"), 0, len(S_VAL) - 1)]

def prob_to_american(p):
    if p <= 0.1:
        return "+9999"
    if p >= 99.9:
        return "-9999"
    if p >= 50.0:
        return f"-{int(round((p / (100.0 - p)) * 100))}"
    return f"+{int(round(((100.0 - p) / p) * 100))}"

st.markdown("""
<style>
    .block-container {
        max-width: 500px !important;
        padding-top: 2.35rem !important;
        padding-bottom: 2.5rem !important;
        padding-left: 0.9rem !important;
        padding-right: 0.9rem !important;
    }
    header[data-testid="stHeader"] {
        background: transparent !important;
    }
    .hero-banner {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 60%, #064e3b 100%);
        border: 1px solid rgba(16, 185, 129, 0.35);
        border-radius: 14px;
        padding: 14px 16px;
        margin-bottom: 12px;
        box-shadow: 0 6px 20px rgba(0,0,0,0.22);
    }
    .hero-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 8px;
    }
    .hero-title {
        font-size: 1.32rem;
        font-weight: 800;
        color: #f8fafc;
        margin: 0;
        letter-spacing: -0.02em;
    }
    .hero-pill {
        background: rgba(16, 185, 129, 0.18);
        color: #34d399;
        border: 1px solid rgba(52, 211, 153, 0.4);
        font-size: 0.68rem;
        font-weight: 700;
        padding: 3px 8px;
        border-radius: 999px;
        white-space: nowrap;
    }
    .hero-sub {
        font-size: 0.78rem;
        color: #94a3b8;
        margin: 4px 0 0 0;
    }
    .sec-hdr {
        font-size: 0.74rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #94a3b8;
        margin: 10px 0 6px 0;
    }
    .spread-cue {
        font-size: 0.73rem;
        margin-top: -6px;
        margin-bottom: 6px;
        padding: 4px 8px;
        border-radius: 6px;
        background: rgba(148, 163, 184, 0.09);
        color: #cbd5e1;
    }
    .cue-fav { color: #34d399; font-weight: 700; }
    .cue-dog { color: #fbbf24; font-weight: 700; }
    .inj-box {
        background: rgba(15, 23, 42, 0.65);
        border: 1px solid rgba(148, 163, 184, 0.22);
        border-radius: 10px;
        padding: 8px 10px;
        margin-top: -4px;
        margin-bottom: 8px;
        font-size: 0.74rem;
    }
    .inj-rec {
        color: #38bdf8;
        font-weight: 700;
        margin-bottom: 4px;
        font-size: 0.72rem;
    }
    .inj-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 2px 0;
        border-top: 1px solid rgba(148, 163, 184, 0.1);
        color: #e2e8f0;
    }
    .tag-out { background: rgba(239, 68, 68, 0.22); color: #fca5a5; padding: 1px 5px; border-radius: 4px; font-weight: 700; font-size: 0.66rem; }
    .tag-dbt { background: rgba(249, 115, 22, 0.22); color: #fdba74; padding: 1px 5px; border-radius: 4px; font-weight: 700; font-size: 0.66rem; }
    .tag-q   { background: rgba(234, 179, 8, 0.22);  color: #fde047; padding: 1px 5px; border-radius: 4px; font-weight: 700; font-size: 0.66rem; }
    .env-rec {
        background: rgba(15, 23, 42, 0.55);
        border: 1px solid rgba(56, 189, 248, 0.25);
        border-radius: 8px;
        padding: 6px 9px;
        margin-top: -4px;
        margin-bottom: 8px;
        font-size: 0.72rem;
        color: #cbd5e1;
    }
    .env-rec b { color: #38bdf8; }
    .pick-card {
        border-radius: 12px;
        padding: 12px 14px;
        margin-bottom: 10px;
    }
    .tier-1 {
        background: linear-gradient(135deg, rgba(6, 78, 59, 0.55), rgba(15, 23, 42, 0.92));
        border: 1.5px solid #10b981;
        box-shadow: 0 0 18px rgba(16, 185, 129, 0.22);
    }
    .tier-2 {
        background: linear-gradient(135deg, rgba(120, 53, 15, 0.45), rgba(15, 23, 42, 0.92));
        border: 1.5px solid #f59e0b;
        box-shadow: 0 0 14px rgba(245, 158, 11, 0.16);
    }
    .tier-3 {
        background: rgba(15, 23, 42, 0.72);
        border: 1px solid rgba(148, 163, 184, 0.25);
    }
    .pick-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 8px;
    }
    .pick-name {
        font-size: 1.02rem;
        font-weight: 800;
        color: #f8fafc;
    }
    .pick-pct {
        font-size: 1.05rem;
        font-weight: 800;
    }
    .t1-txt { color: #34d399; }
    .t2-txt { color: #fbbf24; }
    .t3-txt { color: #94a3b8; }
    .pick-badge {
        display: inline-block;
        font-size: 0.68rem;
        font-weight: 700;
        padding: 2px 7px;
        border-radius: 6px;
        margin: 4px 0 6px 0;
    }
    .b-t1 { background: rgba(16, 185, 129, 0.22); color: #6ee7b7; }
    .b-t2 { background: rgba(245, 158, 11, 0.22); color: #fcd34d; }
    .b-t3 { background: rgba(148, 163, 184, 0.18); color: #cbd5e1; }
    .pick-why {
        font-size: 0.76rem;
        color: #e2e8f0;
        line-height: 1.38;
        background: rgba(2, 6, 23, 0.45);
        padding: 7px 9px;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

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
            df = pd.read_html(StringIO(requests.get(u, headers={"User-Agent": "Mozilla/5.0"}, timeout=10).text))[0]
            df.columns = [str(c).strip() for c in df.columns]
            sc = [c for c in df.columns if c.isdigit() and len(c) == 4][0]
            c = pd.DataFrame({"Team": df["Team"].astype(str).str.strip()})
            for src, dst in [(sc, "S"), ("Last 3", "L3"), ("Home", "H"), ("Away", "A")]:
                if src in df.columns:
                    c[dst] = pd.to_numeric(df[src].astype(str).str.replace("%", "", regex=False), errors="coerce")
                else:
                    c[dst] = c["S"]
            out[k] = c.set_index("Team")
        except Exception:
            out[k] = None
    return out

def get_metrics(tr, away, home, ou_tot=44.5):
    ap, hp, asd, hsd, pdlt, ra, rh, ok = 22.4, 22.4, 9.8, 9.8, 0.0, 0.0, 0.0, False
    a_off_blend, h_off_blend, a_def_blend, h_def_blend = 22.4, 22.4, 22.4, 22.4
    pace_avg = 27.5
    if tr.get("off") is not None and tr.get("def") is not None:
        o, d = tr["off"], tr["def"]
        if away in o.index and home in o.index:
            ok = True
            # Fix #3: 50% Season + 50% Last 3 Games form blend to capture mid-season QB/scheme shifts
            a_off_blend = 0.50 * (0.65 * o.loc[away, "S"] + 0.35 * o.loc[away, "A"]) + 0.50 * o.loc[away, "L3"]
            h_off_blend = 0.50 * (0.65 * o.loc[home, "S"] + 0.35 * o.loc[home, "H"]) + 0.50 * o.loc[home, "L3"]
            a_def_blend = 0.50 * (0.65 * d.loc[away, "S"] + 0.35 * d.loc[away, "A"]) + 0.50 * d.loc[away, "L3"]
            h_def_blend = 0.50 * (0.65 * d.loc[home, "S"] + 0.35 * d.loc[home, "H"]) + 0.50 * d.loc[home, "L3"]
            ap = (a_off_blend + h_def_blend) / 2.0
            hp = (h_off_blend + a_def_blend) / 2.0
            # Fix #4: Dynamic SD scaled by team recent volatility AND game total environment
            tot_scale = np.clip(ou_tot / 45.0, 0.86, 1.16)
            asd = round(float(np.clip((8.4 + 0.25 * abs(o.loc[away, "L3"] - o.loc[away, "S"]) + 0.05 * ap) * tot_scale, 7.8, 12.8)), 1)
            hsd = round(float(np.clip((8.4 + 0.25 * abs(o.loc[home, "L3"] - o.loc[home, "S"]) + 0.05 * hp) * tot_scale, 7.8, 12.8)), 1)
    if tr.get("pace") is not None and away in tr["pace"].index and home in tr["pace"].index:
        p = tr["pace"]
        pace_avg = float((p.loc[away, "S"] + p.loc[home, "S"]) / 2.0)
        pdlt = round(float(pace_avg - p["S"].mean()), 2)
    if tr.get("rz") is not None and tr.get("to") is not None:
        rz, to = tr["rz"], tr["to"]
        if away in rz.index and home in rz.index and away in to.index and home in to.index:
            ra = ((0.565 - rz.loc[away, "S"] / 100.0) * 3.5) + (-to.loc[away, "S"] * 0.75)
            rh = ((0.565 - rz.loc[home, "S"] / 100.0) * 3.5) + (-to.loc[home, "S"] * 0.75)
    return ok, round(ap, 1), round(hp, 1), asd, hsd, pdlt, round(ra, 2), round(rh, 2), round(a_off_blend, 1), round(h_off_blend, 1), round(a_def_blend, 1), round(h_def_blend, 1), round(pace_avg, 1)

@st.cache_data(ttl=900, show_spinner=False)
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
            if status not in ("Out", "Doubtful", "Questionable"):
                continue
            athlete = item.get("athlete", {})
            details = item.get("details", {})
            players.append({
                "name": athlete.get("displayName", "Unknown"),
                "pos": athlete.get("position", {}).get("abbreviation", "-"),
                "status": status,
                "injury": details.get("type", "") or "Injury"
            })
        injuries_by_team[team_name] = players
    return injuries_by_team

OFF_POS = {"QB", "RB", "WR", "TE", "OT", "OG", "C", "OL", "LT", "RT", "LG", "RG"}
DEF_POS = {"DE", "DT", "DL", "EDGE", "LB", "ILB", "OLB", "MLB", "CB", "S", "FS", "SS", "DB"}

def recommend_injury_option(players):
    if not players:
        return 0, "Healthy / Priced In (0.0) - No Out/Q starters"
    out_or_dbt = [p for p in players if p["status"] in ("Out", "Doubtful")]
    q_players = [p for p in players if p["status"] == "Questionable"]
    qb_out = [p for p in out_or_dbt if p["pos"] == "QB"]
    qb_q = [p for p in q_players if p["pos"] == "QB"]
    off_out = [p for p in out_or_dbt if p["pos"] in OFF_POS and p["pos"] != "QB"]
    def_out = [p for p in out_or_dbt if p["pos"] in DEF_POS]

    # Fix #1 & #2: Priced-in QB1 Out uses 0.0 pts + backup SD bump (no double-counting Vegas);
    # Defensive starters Out route +pts to opponent's offense instead of penalizing own offense.
    if qb_out:
        return 1, f"QB1 Out - Priced In (0.0 + SD) ({qb_out[0]['name']} {qb_out[0]['status']})"
    if len(off_out) >= 2:
        return 4, f"2+ Off Starters Out (-2.0) ({len(off_out)} off Out/Dbt)"
    if len(def_out) >= 2:
        return 6, f"2+ Def Starters Out (+2.0 Opp) ({len(def_out)} def Out/Dbt)"
    if len(off_out) == 1:
        return 3, f"Off WR1/RB1/OL Out (-1.5) ({off_out[0]['name']} {off_out[0]['status']})"
    if len(def_out) == 1:
        return 5, f"Def Edge/CB1 Out (+1.5 Opp) ({def_out[0]['name']} {def_out[0]['status']})"
    if qb_q:
        return 1, f"QB1 Out - Priced In (0.0 + SD) ({qb_q[0]['name']} Q - monitor)"
    if len(q_players) >= 2:
        return 0, f"Healthy / Priced In (0.0) ({len(q_players)} Q - priced in)"
    return 0, f"Healthy / Priced In (0.0) ({q_players[0]['name']} Q)"

@st.cache_data(ttl=1800, show_spinner=False)
def fetch_venue_and_weather(away_team, home_team):
    venue_name, is_dome, lat, lon = STADIUMS.get(home_team, ("Home Stadium", False, 39.8, -98.5))
    intl_flag = False
    away_full = ESPN_TEAM_MAP.get(away_team, away_team)
    home_full = ESPN_TEAM_MAP.get(home_team, home_team)
    try:
        sb = requests.get("https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard", timeout=6).json()
        for ev in sb.get("events", []):
            comp = ev.get("competitions", [{}])[0]
            names = [c.get("team", {}).get("displayName", "") for c in comp.get("competitors", [])]
            if away_full in names and home_full in names:
                v = comp.get("venue", {})
                v_name = v.get("fullName", "")
                city = v.get("address", {}).get("city", "")
                country = v.get("address", {}).get("country", "USA")
                indoor = bool(v.get("indoor", is_dome))
                check_str = f"{v_name} {city} {country}".lower()
                matched_intl = next((val for key, val in INTL_SITES.items() if key in check_str), None)
                if matched_intl:
                    venue_name, is_dome, lat, lon = matched_intl
                    intl_flag = True
                elif v_name:
                    venue_name = f"{v_name} ({city})" if city else v_name
                    is_dome = indoor
                break
    except Exception:
        pass

    if is_dome:
        return 0, f"Dome / Calm (0.0) - {venue_name} (Indoor)"

    try:
        w_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_f,wind_speed_10m,precipitation&wind_speed_unit=mph&temperature_unit=fahrenheit"
        cur = requests.get(w_url, timeout=6).json().get("current", {})
        wind_mph = float(cur.get("wind_speed_10m", 6.0))
        precip = float(cur.get("precipitation", 0.0))
        temp_f = float(cur.get("temperature_f", 55.0))
        tag = "Intl Outdoor" if intl_flag else "Outdoor"
        info = f"{venue_name} [{tag}: {int(round(temp_f))}F, {int(round(wind_mph))} mph]"
        if wind_mph >= 20 or (wind_mph >= 16 and precip > 0.05):
            return 3, f"20+ mph / Snow (-4.5) - {info}"
        if wind_mph >= 16 or precip > 0.05:
            return 2, f"16-20 mph Windy/Wet (-2.5) - {info}"
        if wind_mph >= 12 or precip > 0.0:
            return 1, f"12-15 mph Breeze (-1.0) - {info}"
        return 0, f"Dome / Calm (0.0) - {info}"
    except Exception:
        return 0, f"Dome / Calm (0.0) - {venue_name}"

def recommend_game_script(h_sprd, ou_tot, a_off, h_off, a_def, h_def, pace_avg):
    if abs(h_sprd) >= 10.0:
        return 3, f"Blowout 10+ (-0.25) - {abs(h_sprd):.1f}-pt spread favors clock kill"
    if ou_tot >= 48.5 and (a_off + h_off) >= 48.0:
        return 1, f"Shootout (+0.35) - High {ou_tot:.1f} total & strong offenses ({a_off}/{h_off} PPG)"
    if ou_tot <= 41.5 or (a_def <= 19.5 and h_def <= 19.5) or pace_avg >= 28.5:
        return 2, f"Run Heavy (-0.15) - Low {ou_tot:.1f} total / stingy defenses ({a_def}/{h_def} PA)"
    return 0, f"Normal Game Play (+0.20) - Balanced {ou_tot:.1f} O/U & {pace_avg:.1f}s pace"

st.session_state.setdefault("gamelog", pd.DataFrame(columns=["Date", "Matchup", "Home Line", "Model Line", "Edge", "O/U", "Model Tot", "ML Win %", "Best Play", "Tier", "Hit %"]))
st.session_state.setdefault("res", None)

st.markdown("""
<div class="hero-banner">
    <div class="hero-top">
        <div class="hero-title">🏈 Degen Edge Sim</div>
        <div class="hero-pill">85/15 SHARP MODEL</div>
    </div>
    <div class="hero-sub">10,000-Trial NFL Monte Carlo • Live Injuries, Venue Weather & Key Numbers</div>
</div>
""", unsafe_allow_html=True)

t_sim, t_log, t_how = st.tabs(["🏈 Simulate", f"📒 GameLog ({len(st.session_state.gamelog)})", "ℹ️ Guide"])

with t_sim:
    tr = load_tr()
    inj_data = fetch_nfl_injuries()

    st.markdown('<div class="sec-hdr">1. Matchup & Vegas Lines</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    away_t = c1.selectbox("Away Team", TEAMS, index=20)
    home_t = c2.selectbox("Home Team", TEAMS, index=21)

    c3, c4 = st.columns(2)
    h_sprd = c3.number_input("🏠 Home Team Spread", value=4.5, step=0.5, format="%.1f")
    ou_tot = c4.number_input("🎯 Vegas O/U Total", value=39.5, step=0.5, format="%.1f")

    a_sprd = -h_sprd
    if h_sprd < 0:
        cue_html = f'<span class="cue-fav">(-) {home_t} Favorite ({h_sprd:+.1f})</span> • {away_t} Underdog ({a_sprd:+.1f})'
    elif h_sprd > 0:
        cue_html = f'<span class="cue-dog">(+) {home_t} Underdog ({h_sprd:+.1f})</span> • {away_t} Favorite ({a_sprd:+.1f})'
    else:
        cue_html = f'Pick\'em (0.0) • Even matchup'
    st.markdown(f'<div class="spread-cue">{cue_html}</div>', unsafe_allow_html=True)

    a_veg = (ou_tot / 2.0) - (a_sprd / 2.0)
    h_veg = (ou_tot / 2.0) - (h_sprd / 2.0)
    ok, a_pwr, h_pwr, a_sd, h_sd, pace_d, reg_a, reg_h, a_off, h_off, a_def, h_def, pace_avg = get_metrics(tr, away_t, home_t, ou_tot)
    if not ok:
        a_pwr, h_pwr = a_veg, h_veg

    st.markdown('<div class="sec-hdr">2. Injuries & Auto-Recommendations</div>', unsafe_allow_html=True)
    # Tuple format: (Label, own_team_pts, opp_team_pts, sd_multiplier)
    i_opts = [
        ("Healthy / Priced In (0.0) - Normal/priced", 0.0, 0.0, 1.00),
        ("QB1 Out - Priced In (0.0 + SD) - Line moved", 0.0, 0.0, 1.15),
        ("QB1 Out - Late Scratch (-4.5) - Unpriced", -4.5, 0.0, 1.15),
        ("Off WR1/RB1/OL Out (-1.5) - Unpriced skill/OL", -1.5, 0.0, 1.00),
        ("2+ Off Starters Out (-2.0) - Off unit cluster", -2.0, 0.0, 1.00),
        ("Def Edge/CB1 Out (+1.5 Opp) - Boosts opp pts", 0.0, 1.5, 1.00),
        ("2+ Def Starters Out (+2.0 Opp) - Boosts opp pts", 0.0, 2.0, 1.00),
    ]

    away_inj_list = inj_data.get(ESPN_TEAM_MAP.get(away_t, away_t), [])
    home_inj_list = inj_data.get(ESPN_TEAM_MAP.get(home_t, home_t), [])
    a_rec_idx, a_rec_txt = recommend_injury_option(away_inj_list)
    h_rec_idx, h_rec_txt = recommend_injury_option(home_inj_list)

    i1, i2 = st.columns(2)
    with i1:
        a_choice = st.selectbox(f"{away_t} Injury", i_opts, index=a_rec_idx, format_func=lambda x: x[0], key=f"inj_a_{away_t}")
        rows_html = ""
        if away_inj_list:
            for p in away_inj_list[:6]:
                cls = "tag-out" if p["status"] == "Out" else ("tag-dbt" if p["status"] == "Doubtful" else "tag-q")
                short_st = "OUT" if p["status"] == "Out" else ("DBT" if p["status"] == "Doubtful" else "Q")
                rows_html += f'<div class="inj-row"><span><b>{p["name"]}</b> ({p["pos"]})</span><span class="{cls}">{short_st}</span></div>'
        else:
            rows_html = '<div class="inj-row"><span>No Out/Doubtful/Q listed</span></div>'
        st.markdown(f'<div class="inj-box"><div class="inj-rec">💡 Rec: {a_rec_txt}</div>{rows_html}</div>', unsafe_allow_html=True)

    with i2:
        h_choice = st.selectbox(f"{home_t} Injury", i_opts, index=h_rec_idx, format_func=lambda x: x[0], key=f"inj_h_{home_t}")
        rows_html = ""
        if home_inj_list:
            for p in home_inj_list[:6]:
                cls = "tag-out" if p["status"] == "Out" else ("tag-dbt" if p["status"] == "Doubtful" else "tag-q")
                short_st = "OUT" if p["status"] == "Out" else ("DBT" if p["status"] == "Doubtful" else "Q")
                rows_html += f'<div class="inj-row"><span><b>{p["name"]}</b> ({p["pos"]})</span><span class="{cls}">{short_st}</span></div>'
        else:
            rows_html = '<div class="inj-row"><span>No Out/Doubtful/Q listed</span></div>'
        st.markdown(f'<div class="inj-box"><div class="inj-rec">💡 Rec: {h_rec_txt}</div>{rows_html}</div>', unsafe_allow_html=True)

    st.markdown('<div class="sec-hdr">3. Venue Weather & Game Script</div>', unsafe_allow_html=True)
    w_opts = [
        ("Dome / Calm (0.0) - Indoor / <12 mph", 0.0),
        ("12-15 mph Breeze (-1.0) - Slight drag", -1.0),
        ("16-20 mph Windy/Wet (-2.5) - Pass/kick hit", -2.5),
        ("20+ mph / Snow (-4.5) - Heavy weather", -4.5),
    ]
    s_opts = [
        ("Normal Game Play (+0.20) - Standard script", 0.20),
        ("Shootout (+0.35) - High pace/scoring", 0.35),
        ("Run Heavy (-0.15) - Clock grind/defense", -0.15),
        ("Blowout 10+ (-0.25) - Garbage time/backups", -0.25),
    ]

    w_rec_idx, w_rec_txt = fetch_venue_and_weather(away_t, home_t)
    s_rec_idx, s_rec_txt = recommend_game_script(h_sprd, ou_tot, a_off, h_off, a_def, h_def, pace_avg)

    e1, e2 = st.columns(2)
    with e1:
        w_choice = st.selectbox("Weather / Venue", w_opts, index=w_rec_idx, format_func=lambda x: x[0], key=f"wx_{away_t}_{home_t}")
        st.markdown(f'<div class="env-rec">💡 <b>Weather Rec:</b> {w_rec_txt}</div>', unsafe_allow_html=True)
    with e2:
        s_choice = st.selectbox("Game Script", s_opts, index=s_rec_idx, format_func=lambda x: x[0], key=f"gs_{away_t}_{home_t}_{h_sprd}_{ou_tot}")
        st.markdown(f'<div class="env-rec">💡 <b>Script Rec:</b> {s_rec_txt}</div>', unsafe_allow_html=True)

    b1, b2 = st.columns([4, 1])
    run_btn = b1.button("🚀 Run 10,000 Simulations", type="primary", use_container_width=True)
    if b2.button("🔄", use_container_width=True, help="Reset results"):
        st.session_state.res = None
        st.rerun()

    if run_btn:
        wind = w_choice[1]
        corr = s_choice[1]
        _, a_own_inj, a_opp_inj, a_sd_mult = a_choice
        _, h_own_inj, h_opp_inj, h_sd_mult = h_choice

        # Fix #2: Apply own offensive injury to own score, and opponent defensive injury boost to own score
        a_net_inj = a_own_inj + h_opp_inj
        h_net_inj = h_own_inj + a_opp_inj

        rng = np.random.default_rng()
        am = max(3.0, VEGAS_WEIGHT * a_veg + (1.0 - VEGAS_WEIGHT) * a_pwr - pace_d * 0.225 + wind / 2.0 + reg_a + a_net_inj)
        hm = max(3.0, VEGAS_WEIGHT * h_veg + (1.0 - VEGAS_WEIGHT) * h_pwr - pace_d * 0.225 + wind / 2.0 + reg_h + h_net_inj)

        eff_a_sd = a_sd * a_sd_mult
        eff_h_sd = h_sd * h_sd_mult

        z1, z2 = rng.standard_normal(10000), rng.standard_normal(10000)
        sa = map_score(np.maximum(0.0, am + (corr * z1 + np.sqrt(max(0.0, 1 - corr**2)) * z2) * eff_a_sd))
        sh = map_score(np.maximum(0.0, hm + z1 * eff_h_sd))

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

        aw_raw = float(np.mean(sa > sh) * 100)
        hw_raw = float(np.mean(sh > sa) * 100)
        tie_p = float(np.mean(sa == sh) * 100)
        decided = max(0.01, aw_raw + hw_raw)
        aw_nt = (aw_raw / decided) * 100
        hw_nt = (hw_raw / decided) * 100

        pa, ph = float(np.mean(sa)), float(np.mean(sh))
        model_h_line = round(pa - ph, 1)

        def build_why(market_type, team_name, line_val, pct):
            parts = []
            if market_type == "away_ats":
                cushion = (pa - ph) - (-line_val)
                parts.append(f"Sim projects {away_t} {pa:.1f} vs {home_t} {ph:.1f} ({cushion:+.1f} pts vs {line_val:+.1f} spread).")
                if a_pwr > a_veg + 0.5:
                    parts.append(f"{away_t} blended power ({a_pwr:.1f}) grades higher than Vegas implied ({a_veg:.1f}).")
            elif market_type == "home_ats":
                cushion = (ph - pa) + line_val
                parts.append(f"Sim projects {home_t} {ph:.1f} vs {away_t} {pa:.1f} ({cushion:+.1f} pts cushion on {line_val:+.1f}).")
                if h_pwr > h_veg + 0.5:
                    parts.append(f"{home_t} blended power ({h_pwr:.1f}) outpaces Vegas implied ({h_veg:.1f}).")
            elif market_type == "over":
                diff = (pa + ph) - ou_tot
                parts.append(f"Projected total of {pa + ph:.1f} clears {ou_tot:.1f} by {diff:+.1f} pts ({a_off:.1f}/{h_off:.1f} L3-blended PPG).")
                if pace_d < -0.3:
                    parts.append(f"Fast combined tempo ({pace_avg:.1f}s/play) adds extra drives.")
            else:
                diff = ou_tot - (pa + ph)
                parts.append(f"Projected total of {pa + ph:.1f} stays {diff:+.1f} pts under {ou_tot:.1f} ({a_def:.1f}/{h_def:.1f} PPG allowed).")
                if wind < 0:
                    parts.append(f"Weather drag ({wind:+.1f} pts) suppresses scoring efficiency.")
            if a_net_inj != 0 or h_net_inj != 0:
                parts.append(f"Net injury adjustment: {away_t} {a_net_inj:+.1f} pts, {home_t} {h_net_inj:+.1f} pts.")
            elif a_sd_mult > 1.0 or h_sd_mult > 1.0:
                parts.append("Priced-in backup QB keeps 0.0 pt mean with +15% score volatility.")
            return " ".join(parts)

        picks = [
            {"label": f"{away_t} {a_sprd:+.1f}", "pct": a_cov, "why": build_why("away_ats", away_t, a_sprd, a_cov)},
            {"label": f"{home_t} {h_sprd:+.1f}", "pct": h_cov, "why": build_why("home_ats", home_t, h_sprd, h_cov)},
            {"label": f"Over {ou_tot:.1f}", "pct": ov_p, "why": build_why("over", "", ou_tot, ov_p)},
            {"label": f"Under {ou_tot:.1f}", "pct": un_p, "why": build_why("under", "", ou_tot, un_p)},
        ]
        picks.sort(key=lambda x: x["pct"], reverse=True)
        top = picks[0]
        top_tier = "Tier 1 • Strong Play" if top["pct"] >= 56.0 else ("Tier 2 • Value Lean" if top["pct"] >= 53.5 else "Tier 3 • Pass (<53.5%)")

        st.session_state.res = {
            "at": away_t, "ht": home_t, "as": a_sprd, "hs": h_sprd, "ou": ou_tot,
            "pa": pa, "ph": ph, "ps": model_h_line, "pt": round(pa + ph, 1),
            "aw": aw_raw, "hw": hw_raw, "tie": tie_p, "aw_nt": aw_nt, "hw_nt": hw_nt,
            "picks": picks, "bb": top["label"], "bp": top["pct"], "tr": top_tier
        }

    if st.session_state.res:
        r = st.session_state.res
        st.markdown('<div class="sec-hdr">4. Simulation Results & Ranked Picks</div>', unsafe_allow_html=True)
        m1, m2, m3 = st.columns(3)
        m1.metric("Proj Score", f"{r['pa']:.1f} - {r['ph']:.1f}")
        m2.metric("Model Home Line", f"{r['ps']:+.1f}", delta=f"{r['ps'] - r['hs']:+.1f} edge", delta_color="off")
        m3.metric("Model Total", f"{r['pt']:.1f}", delta=f"{r['pt'] - r['ou']:+.1f} edge", delta_color="off")

        with st.container(border=True):
            st.caption("🏆 MONEYLINE OUTCOME WIN %")
            ml1, ml2, ml3 = st.columns([2, 2, 1])
            ml1.metric(f"{r['at']} ML", f"{r['aw']:.1f}%", delta=f"Fair {prob_to_american(r['aw_nt'])}", delta_color="off")
            ml2.metric(f"{r['ht']} ML", f"{r['hw']:.1f}%", delta=f"Fair {prob_to_american(r['hw_nt'])}", delta_color="off")
            ml3.metric("Tie", f"{r['tie']:.1f}%")

        for p in r["picks"]:
            pct = p["pct"]
            if pct >= 56.0:
                c_cls, t_cls, b_cls, badge = "tier-1", "t1-txt", "b-t1", "🔥 TIER 1 • STRONG PLAY (56.0%+)"
            elif pct >= 53.5:
                c_cls, t_cls, b_cls, badge = "tier-2", "t2-txt", "b-t2", "⚡ TIER 2 • VALUE LEAN (53.5–55.9%)"
            else:
                c_cls, t_cls, b_cls, badge = "tier-3", "t3-txt", "b-t3", "➖ TIER 3 • PASS (<53.5%)"
            edge_be = pct - 52.4
            st.markdown(f"""
            <div class="pick-card {c_cls}">
                <div class="pick-top">
                    <div class="pick-name">{p['label']}</div>
                    <div class="pick-pct {t_cls}">{pct:.1f}% <span style="font-size:0.72rem;font-weight:600;">({edge_be:+.1f}% vs -110)</span></div>
                </div>
                <div class="pick-badge {b_cls}">{badge}</div>
                <div class="pick-why"><b>WHY:</b> {p['why']}</div>
            </div>
            """, unsafe_allow_html=True)

        if st.button("📝 Save Top Pick to GameLog", use_container_width=True):
            row = pd.DataFrame([{
                "Date": datetime.now().strftime("%m/%d %H:%M"),
                "Matchup": f"{r['at']} @ {r['ht']}",
                "Home Line": r["hs"],
                "Model Line": r["ps"],
                "Edge": round(r["ps"] - r["hs"], 1),
                "O/U": r["ou"],
                "Model Tot": r["pt"],
                "ML Win %": f"{r['aw']:.1f}% / {r['hw']:.1f}%",
                "Best Play": r["bb"],
                "Tier": r["tr"],
                "Hit %": round(r["bp"], 1)
            }])
            st.session_state.gamelog = pd.concat([st.session_state.gamelog, row], ignore_index=True)
            st.toast("Saved to GameLog!", icon="✅")

with t_log:
    st.subheader("Saved Picks & Edges")
    if len(st.session_state.gamelog) > 0:
        st.dataframe(st.session_state.gamelog, use_container_width=True, hide_index=True)
        st.download_button("⬇️ Download CSV", st.session_state.gamelog.to_csv(index=False).encode("utf-8"), f"degen_edge_{datetime.now().strftime('%Y%m%d')}.csv", "text/csv", use_container_width=True)
    else:
        st.info("No picks saved yet. Run a simulation and tap Save Top Pick to GameLog.")

with t_how:
    st.subheader("Model Engine & Tiers")
    st.write("• **85/15 Sharp Blend:** Combines 85% Vegas market efficiency with 15% live TeamRankings power ratings (50% Season + 50% Last 3 Games form), pace, and red-zone/turnover regression onto discrete NFL key numbers.\n\n• **Smart Injury Routing:** Priced-in backup QBs keep a 0.0 pt mean with +15% volatility so Vegas lines aren't double-counted. Defensive starters Out add points to the opponent's projected score.\n\n• **Confidence Tiers:** Tier 1 (56.0%+) Strong Play • Tier 2 (53.5–55.9%) Value Lean above 52.4% (-110) break-even • Tier 3 (<53.5%) Pass.")
