import streamlit as st
import numpy as np
import pandas as pd
import requests
from io import StringIO
from datetime import datetime

st.set_page_config(page_title="Degen Edge Sim", page_icon="🏈", layout="centered")

# --- CUSTOM MODERN SPORTSBOOK UI STYLING ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

.block-container {
    padding-top: 3.5rem !important;
    padding-bottom: 3rem !important;
    max-width: 720px;
    margin: 0 auto !important;
}

/* Header Banner */
.hero-header {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 60%, #064e3b 100%);
    border: 1px solid rgba(16, 185, 129, 0.35);
    border-radius: 16px;
    padding: 20px 22px;
    margin-bottom: 16px;
    text-align: center;
    box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.35);
}
.hero-title {
    font-size: 1.65rem;
    font-weight: 800;
    color: #f8fafc;
    letter-spacing: -0.02em;
    margin: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
}
.hero-sub {
    font-size: 0.85rem;
    color: #94a3b8;
    margin-top: 5px;
    margin-bottom: 0;
}

/* Spread Confirmation Badge */
.spread-confirm {
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.32);
    color: #e0f2fe;
    border-radius: 10px;
    padding: 8px 12px;
    font-size: 0.84rem;
    font-weight: 600;
    text-align: center;
    margin-top: 8px;
}

/* Read-Only Team Snapshot Cards */
.team-snap-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 10px;
    margin-top: 10px;
}
.team-snap-card {
    background: rgba(15, 23, 42, 0.72);
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 12px;
    padding: 12px 14px;
}
.team-snap-hdr {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
    padding-bottom: 6px;
    border-bottom: 1px solid rgba(148, 163, 184, 0.14);
}
.team-snap-name {
    font-size: 0.96rem;
    font-weight: 800;
    color: #f8fafc;
}
.team-snap-tag {
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    padding: 2px 8px;
    border-radius: 999px;
    background: rgba(56, 189, 248, 0.16);
    color: #38bdf8;
}
.team-snap-tag-home {
    background: rgba(16, 185, 129, 0.16);
    color: #10b981;
}
.team-snap-metrics {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 6px;
    text-align: center;
}
.ts-m-lbl {
    font-size: 0.66rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: #94a3b8;
    font-weight: 600;
}
.ts-m-val {
    font-size: 0.98rem;
    font-weight: 800;
    color: #f1f5f9;
    margin-top: 1px;
}

/* Status Pill */
.status-pill {
    display: block;
    text-align: center;
    padding: 6px 12px;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 600;
    margin-top: 10px;
}
.status-live {
    background: rgba(16, 185, 129, 0.14);
    color: #10b981;
    border: 1px solid rgba(16, 185, 129, 0.3);
}
.status-offline {
    background: rgba(245, 158, 11, 0.14);
    color: #f59e0b;
    border: 1px solid rgba(245, 158, 11, 0.3);
}

/* Best Play Hero Card */
.pick-banner {
    border-radius: 14px;
    padding: 18px 20px;
    margin-bottom: 14px;
    text-align: center;
    border: 1px solid rgba(148, 163, 184, 0.25);
}
.tier-1 {
    background: linear-gradient(135deg, rgba(6, 78, 59, 0.92), rgba(15, 23, 42, 0.96));
    border-color: #10b981;
}
.tier-2 {
    background: linear-gradient(135deg, rgba(120, 53, 15, 0.88), rgba(15, 23, 42, 0.96));
    border-color: #f59e0b;
}
.tier-3 {
    background: linear-gradient(135deg, rgba(30, 41, 59, 0.92), rgba(15, 23, 42, 0.96));
    border-color: #64748b;
}
.tier-badge {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    padding: 3px 10px;
    border-radius: 999px;
    margin-bottom: 6px;
}
.badge-1 { background: #10b981; color: #022c22; }
.badge-2 { background: #f59e0b; color: #451a03; }
.badge-3 { background: #475569; color: #f8fafc; }

.pick-title {
    font-size: 1.5rem;
    font-weight: 800;
    color: #ffffff;
    margin: 2px 0;
}
.pick-sub {
    font-size: 0.8rem;
    color: #cbd5e1;
    margin: 0;
}

/* Metric Cards */
.stat-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    margin: 12px 0;
}
.stat-box {
    background: rgba(30, 41, 59, 0.65);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 12px;
    padding: 12px 10px;
    text-align: center;
}
.stat-lbl {
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #94a3b8;
    font-weight: 600;
}
.stat-val {
    font-size: 1.2rem;
    font-weight: 800;
    color: #f8fafc;
    margin-top: 2px;
}
.stat-delta {
    font-size: 0.76rem;
    font-weight: 600;
    color: #38bdf8;
    margin-top: 2px;
}

/* Market Cards */
.mkt-card {
    background: rgba(15, 23, 42, 0.65);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 12px;
    padding: 14px;
    height: 100%;
}
.mkt-hdr {
    font-size: 0.82rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: #94a3b8;
    margin-bottom: 10px;
}
.mkt-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 6px 0;
    border-bottom: 1px solid rgba(148, 163, 184, 0.12);
    font-size: 0.92rem;
}
.mkt-row:last-child { border-bottom: none; }
.mkt-pct {
    font-weight: 800;
    font-size: 0.98rem;
}
.pct-hot { color: #10b981; }
.pct-warm { color: #f59e0b; }
.pct-cold { color: #e2e8f0; }

/* Moneyline Split Bar */
.ml-bar-wrap {
    width: 100%;
    height: 10px;
    background: #334155;
    border-radius: 999px;
    overflow: hidden;
    display: flex;
    margin: 8px 0 6px 0;
}
.ml-bar-away { background: #38bdf8; height: 100%; }
.ml-bar-home { background: #10b981; height: 100%; }

/* Tabs polish */
.stTabs [data-baseweb="tab-list"] {
    gap: 6px;
    background: rgba(15, 23, 42, 0.5);
    padding: 5px;
    border-radius: 12px;
    border: 1px solid rgba(148, 163, 184, 0.18);
    justify-content: center;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 600;
}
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

NFLVERSE_TO_TR = {
    "ARI": "Arizona", "ATL": "Atlanta", "BAL": "Baltimore", "BUF": "Buffalo",
    "CAR": "Carolina", "CHI": "Chicago", "CIN": "Cincinnati", "CLE": "Cleveland",
    "DAL": "Dallas", "DEN": "Denver", "DET": "Detroit", "GB": "Green Bay",
    "HOU": "Houston", "IND": "Indianapolis", "JAX": "Jacksonville", "KC": "Kansas City",
    "LV": "Las Vegas", "LAC": "LA Chargers", "LA": "LA Rams", "LAR": "LA Rams",
    "MIA": "Miami", "MIN": "Minnesota", "NE": "New England", "NO": "New Orleans",
    "NYG": "NY Giants", "NYJ": "NY Jets", "PHI": "Philadelphia", "PIT": "Pittsburgh",
    "SF": "San Francisco", "SEA": "Seattle", "TB": "Tampa Bay", "TEN": "Tennessee",
    "WAS": "Washington"
}

# Offline fallback scores (used only if both live nflverse & ESPN feeds are unreachable)
FALLBACK_SHEET1_SCORES = {
    "Arizona": [7, 21, 16, 6, 17, 39, 26, 30, 24, 18, 33, 3, 7],
    "Atlanta": [3, 23, 23, 29, 17, 13, 13, 35, 45, 0, 14],
    "Baltimore": [17, 24, 13, 10, 20, 41, 34, 30, 10, 10, 33, 23],
    "Buffalo": [41, 24, 26, 36, 26, 13, 36, 37, 33, 23, 31, 24],
    "Carolina": [37, 32, 13, 21, 35, 34, 18, 25, 19, 20, 38, 17],
    "Chicago": [3, 27, 23, 30, 27, 21, 27, 59, 7, 31, 34, 39],
    "Cincinnati": [33, 17, 43, 38, 19, 20, 27, 31, 35, 34, 20, 10],
    "Cleveland": [21, 27, 13, 27, 13, 27, 10, 23, 12, 27, 6, 22],
    "Dallas": [37, 31, 16, 30, 40, 51, 38, 20, 34, 13, 38, 27, 10],
    "Denver": [20, 30, 17, 28, 38, 41, 10, 14, 23, 30, 26, 5],
    "Detroit": [31, 31, 20, 19, 35, 31, 35, 31, 26, 45, 19, 20],
    "Green Bay": [14, 31, 23, 27, 10, 22, 20, 17, 17, 45, 13, 33],
    "Houston": [31, 6, 30, 21, 26, 26, 17, 26, 34, 44, 24, 10],
    "Indianapolis": [23, 19, 20, 24, 30, 30, 30, 22, 10, 7, 3],
    "Jacksonville": [34, 35, 19, 31, 42, 37, 13, 22, 33, 40, 18, 9],
    "Kansas City": [31, 33, 22, 35, 34, 10, 24, 30, 3, 24, 35, 17],
    "Las Vegas": [27, 27, 30, 21, 13, 26, 35, 17, 38, 17, 24, 16],
    "LA Chargers": [14, 14, 17, 22, 24, 10, 16, 23, 6, 9, 23, 12],
    "LA Rams": [7, 28, 34, 16, 24, 26, 10, 26, 24, 35, 20, 34],
    "Miami": [10, 24, 19, 9, 12, 13, 13, 10, 28, 22, 9, 10],
    "Minnesota": [39, 15, 16, 6, 28, 30, 9, 23, 23, 15, 30, 10],
    "New England": [20, 45, 26, 27, 26, 10, 6, 29, 24, 24, 10, 35],
    "New Orleans": [27, 24, 13, 10, 23, 17, 20, 30, 24, 34, 13, 9],
    "NY Giants": [28, 12, 36, 27, 21, 23, 23, 6, 27, 27, 19, 34],
    "NY Jets": [17, 17, 25, 33, 12, 23, 24, 12, 19, 12, 27, 23],
    "Philadelphia": [24, 20, 14, 21, 11, 19, 24, 7, 17, 10, 39, 38],
    "Pittsburgh": [20, 30, 34, 27, 27, 13, 3, 24, 26, 16, 18, 16],
    "San Francisco": [35, 36, 24, 23, 38, 35, 20, 27, 32, 20, 46, 33],
    "Seattle": [13, 30, 29, 20, 17, 17, 36, 31, 31, 14, 21, 17],
    "Tampa Bay": [19, 16, 14, 19, 16, 20, 20, 27, 24, 43, 24, 21],
    "Tennessee": [10, 20, 3, 24, 23, 27, 7, 18, 26, 36, 30, 20],
    "Washington": [33, 13, 27, 27, 13, 22, 22, 20, 17, 24, 27, 20],
}

st.session_state.setdefault("gamelog", pd.DataFrame(columns=["Date", "Matchup", "Vegas Line", "Model Line", "Edge", "O/U", "Model Tot", "Tot Edge", "Away ML %", "Home ML %", "Fair ML", "Best Play", "Tier", "Hit %"]))
st.session_state.setdefault("res", None)

@st.cache_data(ttl=21600, show_spinner=False)
def load_live_stdevs():
    """Fetches completed NFL game scores for the active season (Week 1 through Playoffs) and computes live STDEV.S per team."""
    now = datetime.now()
    season = now.year if now.month >= 8 else now.year - 1

    # Primary Source: nflverse live schedules/scores CSV
    try:
        url = "https://raw.githubusercontent.com/nflverse/nfldata/master/data/games.csv"
        resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
        if resp.status_code == 200:
            gdf = pd.read_csv(StringIO(resp.text))
            sub = gdf[(gdf["season"] == season) & gdf["home_score"].notna() & gdf["away_score"].notna()]
            if len(sub) >= 16:
                team_pts = {t: [] for t in TEAMS}
                for _, row in sub.iterrows():
                    ht = NFLVERSE_TO_TR.get(str(row["home_team"]).strip())
                    at = NFLVERSE_TO_TR.get(str(row["away_team"]).strip())
                    if ht in team_pts:
                        team_pts[ht].append(float(row["home_score"]))
                    if at in team_pts:
                        team_pts[at].append(float(row["away_score"]))
                stdevs = {}
                max_wk = int(sub["week"].max()) if "week" in sub.columns else 0
                for t in TEAMS:
                    pts = team_pts[t]
                    if len(pts) > 1:
                        stdevs[t] = round(float(np.std(pts, ddof=1)), 2)
                    else:
                        stdevs[t] = round(float(np.std(FALLBACK_SHEET1_SCORES[t], ddof=1)), 2)
                return True, f"Live NFL {season} (Thru Wk {max_wk})", stdevs
    except Exception:
        pass

    # Secondary Source: ESPN Scoreboard API across Weeks 1-22
    try:
        team_pts = {t: [] for t in TEAMS}
        max_wk = 0
        for stype, max_w in [(2, 18), (3, 5)]:
            for wk in range(1, max_w + 1):
                api_url = f"https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?seasontype={stype}&week={wk}&dates={season}"
                r = requests.get(api_url, timeout=4)
                if r.status_code != 200:
                    break
                events = r.json().get("events", [])
                completed_in_wk = 0
                for ev in events:
                    comp = ev.get("competitions", [{}])[0]
                    if comp.get("status", {}).get("type", {}).get("completed"):
                        completed_in_wk += 1
                        for c in comp.get("competitors", []):
                            abbr = c.get("team", {}).get("abbreviation", "")
                            tm = NFLVERSE_TO_TR.get(abbr)
                            sc = c.get("score")
                            if tm in team_pts and sc is not None:
                                team_pts[tm].append(float(sc))
                if completed_in_wk > 0:
                    max_wk = wk if stype == 2 else 18 + wk
                else:
                    break
        if sum(len(v) for v in team_pts.values()) >= 32:
            stdevs = {
                t: round(float(np.std(team_pts[t], ddof=1)), 2) if len(team_pts[t]) > 1
                else round(float(np.std(FALLBACK_SHEET1_SCORES[t], ddof=1)), 2)
                for t in TEAMS
            }
            return True, f"Live ESPN {season} (Thru Wk {max_wk})", stdevs
    except Exception:
        pass

    fallback_sds = {t: round(float(np.std(FALLBACK_SHEET1_SCORES[t], ddof=1)), 2) for t in TEAMS}
    return False, "Cached Baseline", fallback_sds

NFL_KEY_SCORES = np.array([
    0, 2, 3, 6, 7, 9, 10, 12, 13, 14, 16, 17, 19, 20, 21,
    23, 24, 26, 27, 28, 30, 31, 33, 34, 35, 37, 38, 41, 42, 45, 48, 51, 55
], dtype=float)

def map_score_unbiased(raw_draws, target_mean):
    clipped = np.maximum(0.0, raw_draws)
    clip_shift = float(np.mean(clipped)) - target_mean
    centered = np.maximum(0.0, clipped - clip_shift)
    idx = np.abs(centered[:, None] - NFL_KEY_SCORES[None, :]).argmin(axis=1)
    mapped = NFL_KEY_SCORES[idx]
    disc_shift = float(np.mean(mapped)) - target_mean
    if abs(disc_shift) > 0.15:
        recentered = np.maximum(0.0, centered - disc_shift)
        idx = np.abs(recentered[:, None] - NFL_KEY_SCORES[None, :]).argmin(axis=1)
        mapped = NFL_KEY_SCORES[idx]
    return mapped

def prob_to_american(p):
    if p <= 0.1:
        return "+99900"
    if p >= 99.9:
        return "-99900"
    if p >= 50.0:
        odds = -round((p / (100.0 - p)) * 100)
        return f"{odds}"
    else:
        odds = round(((100.0 - p) / p) * 100)
        return f"+{odds}"

def pct_class(p):
    if p >= 56.0:
        return "pct-hot"
    if p >= 53.5:
        return "pct-warm"
    return "pct-cold"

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
                c[dst] = pd.to_numeric(df[src].astype(str).str.replace("%", "", regex=False), errors="coerce")
            out[k] = c.set_index("Team")
        except Exception:
            out[k] = None
    return out

def get_metrics(tr, live_sds, away, home):
    asd = live_sds.get(away, 9.8)
    hsd = live_sds.get(home, 9.8)
    ap, hp, pdlt, ra, rh, ok = 22.4, 22.4, 0.0, 0.0, 0.0, False
    if tr.get("off") is not None and tr.get("def") is not None:
        o, d = tr["off"], tr["def"]
        if away in o.index and home in o.index:
            ok = True
            ap = (o.loc[away, "A"] + d.loc[home, "H"]) / 2.0
            hp = (o.loc[home, "H"] + d.loc[away, "A"]) / 2.0
    if tr.get("pace") is not None and away in tr["pace"].index and home in tr["pace"].index:
        p = tr["pace"]
        pdlt = round(float(((p.loc[away, "S"] + p.loc[home, "S"]) / 2.0) - p["S"].mean()), 2)
    if tr.get("rz") is not None and tr.get("to") is not None:
        rz, to = tr["rz"], tr["to"]
        if away in rz.index and home in rz.index and away in to.index and home in to.index:
            ra = ((0.565 - rz.loc[away, "S"] / 100.0) * 3.5) + (-to.loc[away, "S"] * 0.75)
            rh = ((0.565 - rz.loc[home, "S"] / 100.0) * 3.5) + (-to.loc[home, "S"] * 0.75)
    return ok, round(ap, 1), round(hp, 1), asd, hsd, pdlt, round(ra, 2), round(rh, 2)

# --- CENTERED HERO HEADER ---
st.markdown("""
<div class="hero-header">
    <div class="hero-title">🏈 DEGEN EDGE SIM</div>
    <p class="hero-sub">10,000-Trial NFL Monte Carlo Betting Engine</p>
</div>
""", unsafe_allow_html=True)

t_sim, t_log, t_how = st.tabs([
    "🏈 Simulate",
    f"📒 GameLog ({len(st.session_state.gamelog)})",
    "ℹ️ How It Works"
])

with t_sim:
    with st.spinner("Syncing live TeamRankings & weekly NFL game logs..."):
        tr = load_tr()
        sd_live, sd_label, live_sds = load_live_stdevs()

    with st.container(border=True):
        st.markdown("##### 1. Matchup & Sportsbook Lines")
        c1, c2 = st.columns(2)
        away_t = c1.selectbox("✈️ Away Team", TEAMS, index=15)
        home_t = c2.selectbox("🏟️ Home Team", TEAMS, index=18)

        c3, c4 = st.columns(2)
        h_sprd = c3.number_input("Home Spread (- Fav / + Dog)", value=-3.0, step=0.5, format="%.1f")
        ou_tot = c4.number_input("Game O/U Total", value=47.5, step=0.5, format="%.1f")

        a_sprd = -h_sprd

        # Live Spread Confirmation Badge
        if h_sprd < 0:
            line_desc = f"📌 Active Line: <b>{home_t} {h_sprd:+.1f}</b> (Home Favorite) &nbsp;|&nbsp; <b>{away_t} {a_sprd:+.1f}</b> (Away Underdog)"
        elif h_sprd > 0:
            line_desc = f"📌 Active Line: <b>{away_t} {a_sprd:+.1f}</b> (Away Favorite) &nbsp;|&nbsp; <b>{home_t} {h_sprd:+.1f}</b> (Home Underdog)"
        else:
            line_desc = f"📌 Active Line: <b>Pick'em (0.0)</b> — {away_t} @ {home_t}"
        st.markdown(f'<div class="spread-confirm">{line_desc}</div>', unsafe_allow_html=True)

        a_veg = (ou_tot / 2.0) - (a_sprd / 2.0)
        h_veg = (ou_tot / 2.0) - (h_sprd / 2.0)
        ok, a_pwr, h_pwr, a_sd, h_sd, pace_d, reg_a, reg_h = get_metrics(tr, live_sds, away_t, home_t)
        if not ok:
            a_pwr, h_pwr = a_veg, h_veg

        # Read-Only Selected Team Power Rating & Std Dev Cards
        st.markdown(f"""
        <div class="team-snap-grid">
            <div class="team-snap-card">
                <div class="team-snap-hdr">
                    <span class="team-snap-name">✈️ {away_t}</span>
                    <span class="team-snap-tag">Away</span>
                </div>
                <div class="team-snap-metrics">
                    <div>
                        <div class="ts-m-lbl">Vegas Imp</div>
                        <div class="ts-m-val">{a_veg:.1f}</div>
                    </div>
                    <div>
                        <div class="ts-m-lbl">Power Rtg</div>
                        <div class="ts-m-val" style="color:#38bdf8;">{a_pwr:.1f}</div>
                    </div>
                    <div>
                        <div class="ts-m-lbl">Std Dev</div>
                        <div class="ts-m-val" style="color:#e2e8f0;">±{a_sd:.2f}</div>
                    </div>
                </div>
            </div>
            <div class="team-snap-card">
                <div class="team-snap-hdr">
                    <span class="team-snap-name">🏟️ {home_t}</span>
                    <span class="team-snap-tag team-snap-tag-home">Home</span>
                </div>
                <div class="team-snap-metrics">
                    <div>
                        <div class="ts-m-lbl">Vegas Imp</div>
                        <div class="ts-m-val">{h_veg:.1f}</div>
                    </div>
                    <div>
                        <div class="ts-m-lbl">Power Rtg</div>
                        <div class="ts-m-val" style="color:#10b981;">{h_pwr:.1f}</div>
                    </div>
                    <div>
                        <div class="ts-m-lbl">Std Dev</div>
                        <div class="ts-m-val" style="color:#e2e8f0;">±{h_sd:.2f}</div>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if ok:
            st.markdown(
                f'<div class="status-pill status-live">🟢 LIVE DATA LOCKED • {sd_label} &amp; TeamRankings Venue Splits</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f'<div class="status-pill status-offline">🟡 OFFLINE FALLBACK • {sd_label} &amp; Vegas Implied Totals</div>',
                unsafe_allow_html=True
            )

    with st.expander("🌦️ Situational Adjustments (Weather, Game Script, Injuries)"):
        w1, w2 = st.columns(2)
        w_map = {0.0: "Dome / Calm (0.0)", -1.0: "12-15 mph Breeze (-1.0)", -2.5: "16-20 mph Windy (-2.5)", -4.5: "20+ mph / Snow (-4.5)"}
        s_map = {0.20: "Normal Game Play (+0.20)", 0.35: "Shootout (+0.35)", -0.15: "Run Heavy (-0.15)", -0.25: "Blowout 10+ (-0.25)"}
        i_opts = [
            ("No injuries (0.0)", 0.0),
            ("QB1 Out — Priced In (-1.5)", -1.5),
            ("QB1 Out (Not Priced In) (-4.5)", -4.5),
            ("Elite WR1 / RB1 Out (-1.5)", -1.5),
            ("Multiple Key Starters Out (-3.0)", -3.0),
            ("Pass Rusher / CB1 Out (-1.0)", -1.0),
        ]
        wind = w1.selectbox("Weather / Wind", list(w_map.keys()), format_func=lambda x: w_map[x])
        corr = w2.selectbox("Game Script", list(s_map.keys()), format_func=lambda x: s_map[x])
        i1, i2 = st.columns(2)
        a_inj = i1.selectbox(f"{away_t} Injury", i_opts, format_func=lambda x: x[0])[1]
        h_inj = i2.selectbox(f"{home_t} Injury", i_opts, format_func=lambda x: x[0])[1]
        qb_var = st.checkbox("Backup QB Volatility (+1.5 Std Dev)", False)

    b1, b2 = st.columns([3, 1])
    run_btn = b1.button("🚀 Run 10,000 Simulations", type="primary", use_container_width=True)
    if b2.button("🔄 Reset", use_container_width=True):
        st.session_state.res = None
        st.rerun()

    if run_btn:
        vw = 0.85
        rng = np.random.default_rng()
        am = max(3.0, vw * a_veg + (1 - vw) * a_pwr - pace_d * 0.225 + wind / 2.0 + reg_a + a_inj)
        hm = max(3.0, vw * h_veg + (1 - vw) * h_pwr - pace_d * 0.225 + wind / 2.0 + reg_h + h_inj)
        sdb = 1.5 if qb_var else 0.0

        z1, z2 = rng.standard_normal(10000), rng.standard_normal(10000)
        raw_a = am + (corr * z1 + np.sqrt(max(0.0, 1 - corr**2)) * z2) * (a_sd + sdb)
        raw_h = hm + z1 * (h_sd + sdb)

        sa = map_score_unbiased(raw_a, am)
        sh = map_score_unbiased(raw_h, hm)

        mg, tot = sh - sa, sa + sh
        hc, ac = np.sum((mg + h_sprd) > 0), np.sum((mg + h_sprd) < 0)
        ov, un = np.sum(tot > ou_tot), np.sum(tot < ou_tot)

        reg_aw = float(np.sum(sa > sh))
        reg_hw = float(np.sum(sh > sa))
        ties = int(np.sum(sa == sh))

        ot_home_share = float(np.clip(0.515 + (hm - am) * 0.015, 0.35, 0.68))
        ot_decided = ties * 0.95
        adj_hw = reg_hw + ot_decided * ot_home_share
        adj_aw = reg_aw + ot_decided * (1.0 - ot_home_share)
        decided_total = max(1.0, adj_aw + adj_hw)

        aw_p = adj_aw / decided_total * 100.0
        hw_p = adj_hw / decided_total * 100.0
        a_ml = prob_to_american(aw_p)
        h_ml = prob_to_american(hw_p)

        h_cov = hc / max(1, hc + ac) * 100.0
        a_cov = ac / max(1, hc + ac) * 100.0
        ov_p = ov / max(1, ov + un) * 100.0
        un_p = un / max(1, ov + un) * 100.0
        pa, ph = float(np.mean(sa)), float(np.mean(sh))

        bets = {f"{away_t} {a_sprd:+.1f}": a_cov, f"{home_t} {h_sprd:+.1f}": h_cov, f"Over {ou_tot}": ov_p, f"Under {ou_tot}": un_p}
        bb = max(bets, key=bets.get)
        bp = bets[bb]
        if bp >= 56.0:
            tr_lbl, tr_cls, bd_cls = "Tier 1 • Strong Play (56.0%+)", "tier-1", "badge-1"
        elif bp >= 53.5:
            tr_lbl, tr_cls, bd_cls = "Tier 2 • Actionable Lean (53.5–55.9%)", "tier-2", "badge-2"
        else:
            tr_lbl, tr_cls, bd_cls = "Tier 3 • Pass (<53.5%)", "tier-3", "badge-3"

        st.session_state.res = {
            "at": away_t, "ht": home_t, "as": a_sprd, "hs": h_sprd, "ou": ou_tot,
            "pa": pa, "ph": ph, "ps": pa - ph, "pt": pa + ph,
            "aw": aw_p, "hw": hw_p, "aml": a_ml, "hml": h_ml,
            "ties": ties, "ot_h": ot_home_share * 100.0,
            "ac": a_cov, "hc": h_cov, "ov": ov_p, "un": un_p,
            "bets": bets, "bb": bb, "bp": bp, "tr": tr_lbl, "tr_cls": tr_cls, "bd_cls": bd_cls,
            "ap": a_pwr, "hp": h_pwr, "av": a_veg, "hv": h_veg,
            "asd": a_sd, "hsd": h_sd,
            "w": wind, "ai": a_inj, "hi": h_inj
        }

    if st.session_state.res:
        r = st.session_state.res

        # --- HERO PICK BANNER ---
        st.markdown(f"""
        <div class="pick-banner {r['tr_cls']}">
            <span class="tier-badge {r['bd_cls']}">{r['tr']}</span>
            <div class="pick-title">🎯 {r['bb']} &nbsp;({r['bp']:.1f}%)</div>
            <p class="pick-sub">Break-Even (-110): 52.4% &nbsp;•&nbsp; Tier 2: 53.5% &nbsp;•&nbsp; Tier 1: 56.0%</p>
        </div>
        """, unsafe_allow_html=True)

        # --- 3 CORE PROJECTION CARDS ---
        st.markdown(f"""
        <div class="stat-grid">
            <div class="stat-box">
                <div class="stat-lbl">Projected Score</div>
                <div class="stat-val">{r['pa']:.1f} – {r['ph']:.1f}</div>
                <div class="stat-delta">{r['at'][:3].upper()} @ {r['ht'][:3].upper()}</div>
            </div>
            <div class="stat-box">
                <div class="stat-lbl">Model Line</div>
                <div class="stat-val">{r['ps']:+.1f}</div>
                <div class="stat-delta">{r['ps'] - r['hs']:+.1f} pt edge vs {r['hs']:+.1f}</div>
            </div>
            <div class="stat-box">
                <div class="stat-lbl">Model Total</div>
                <div class="stat-val">{r['pt']:.1f}</div>
                <div class="stat-delta">{r['pt'] - r['ou']:+.1f} pt edge vs {r['ou']}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # --- MONEYLINE HIT PERCENTAGE & FAIR ODDS CARD ---
        st.markdown(f"""
        <div class="mkt-card" style="margin-bottom: 12px;">
            <div class="mkt-hdr">💰 Moneyline Hit % &amp; Fair Odds (OT-Weighted)</div>
            <div class="mkt-row">
                <span><b>{r['at']}</b> (Away)</span>
                <span><span class="mkt-pct" style="color:#38bdf8;">{r['aw']:.1f}%</span> &nbsp;•&nbsp; Fair ML: <b>{r['aml']}</b></span>
            </div>
            <div class="mkt-row">
                <span><b>{r['ht']}</b> (Home)</span>
                <span><span class="mkt-pct" style="color:#10b981;">{r['hw']:.1f}%</span> &nbsp;•&nbsp; Fair ML: <b>{r['hml']}</b></span>
            </div>
            <div class="ml-bar-wrap">
                <div class="ml-bar-away" style="width:{r['aw']:.1f}%;"></div>
                <div class="ml-bar-home" style="width:{r['hw']:.1f}%;"></div>
            </div>
            <div style="font-size:0.75rem; color:#94a3b8;">Includes OT tie-breaker weighting ({r['ties']} reg ties • {r['ht']} OT win share: {r['ot_h']:.1f}%)</div>
        </div>
        """, unsafe_allow_html=True)

        # --- SIDE-BY-SIDE SPREAD & TOTAL CARDS ---
        g1, g2 = st.columns(2)
        with g1:
            st.markdown(f"""
            <div class="mkt-card">
                <div class="mkt-hdr">🛡️ Spread Cover %</div>
                <div class="mkt-row">
                    <span>{r['at']} ({r['as']:+.1f})</span>
                    <span class="mkt-pct {pct_class(r['ac'])}">{r['ac']:.1f}%</span>
                </div>
                <div class="mkt-row">
                    <span>{r['ht']} ({r['hs']:+.1f})</span>
                    <span class="mkt-pct {pct_class(r['hc'])}">{r['hc']:.1f}%</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with g2:
            st.markdown(f"""
            <div class="mkt-card">
                <div class="mkt-hdr">🔥 Game Total %</div>
                <div class="mkt-row">
                    <span>Over {r['ou']}</span>
                    <span class="mkt-pct {pct_class(r['ov'])}">{r['ov']:.1f}%</span>
                </div>
                <div class="mkt-row">
                    <span>Under {r['ou']}</span>
                    <span class="mkt-pct {pct_class(r['un'])}">{r['un']:.1f}%</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)

        with st.container(border=True):
            st.markdown("##### 📊 All 4 Market Hit Probabilities (%)")
            st.bar_chart(pd.DataFrame({"Hit %": list(r["bets"].values())}, index=list(r["bets"].keys())), height=195)

            reasons = [
                f"Power Ratings project {r['at']} {r['ap']:.1f} (±{r['asd']:.2f} SD) vs {r['ht']} {r['hp']:.1f} (±{r['hsd']:.2f} SD) — Vegas implied: {r['av']:.1f} / {r['hv']:.1f}"
            ]
            if r["w"] < 0:
                reasons.append(f"Weather penalty applied ({r['w']:+.1f} pts)")
            if r["ai"] != 0 or r["hi"] != 0:
                reasons.append(f"Injury impact factored ({r['at']} {r['ai']:+.1f}, {r['ht']} {r['hi']:+.1f})")
            st.info("💡 **Why This Pick?**\n\n" + "\n\n".join(f"• {x}" for x in reasons))

            if st.button("📝 Save Pick to GameLog", type="primary", use_container_width=True):
                row = pd.DataFrame([{
                    "Date": datetime.now().strftime("%m/%d %H:%M"),
                    "Matchup": f"{r['at']} @ {r['ht']}",
                    "Vegas Line": r["hs"],
                    "Model Line": round(r["ps"], 1),
                    "Edge": round(r["ps"] - r["hs"], 1),
                    "O/U": r["ou"],
                    "Model Tot": round(r["pt"], 1),
                    "Tot Edge": round(r["pt"] - r["ou"], 1),
                    "Away ML %": round(r["aw"], 1),
                    "Home ML %": round(r["hw"], 1),
                    "Fair ML": f"{r['aml']} / {r['hml']}",
                    "Best Play": r["bb"],
                    "Tier": r["tr"],
                    "Hit %": round(r["bp"], 1)
                }])
                st.session_state.gamelog = pd.concat([st.session_state.gamelog, row], ignore_index=True)
                st.toast("Saved to GameLog!", icon="✅")

with t_log:
    st.subheader("📒 Saved Picks & Edges")
    if len(st.session_state.gamelog) > 0:
        st.dataframe(st.session_state.gamelog, use_container_width=True, hide_index=True)
        st.download_button(
            "⬇️ Download GameLog CSV",
            st.session_state.gamelog.to_csv(index=False).encode("utf-8"),
            f"degen_edge_{datetime.now().strftime('%Y%m%d')}.csv",
            "text/csv",
            type="primary",
            use_container_width=True
        )
    else:
        st.info("No picks saved yet. Run a simulation on the Simulate tab and tap **Save Pick to GameLog**.")

with t_how:
    st.subheader("ℹ️ How It Works")
    with st.container(border=True):
        st.markdown("##### 1. Matchup & Sportsbook Lines")
        st.write("Select the Away and Home teams, then enter the sportsbook's Home Spread (`-` for Home Favorite, `+` for Home Underdog) and Game O/U Total. The team cards automatically lock in each team's live **Vegas Implied Total**, **Power Rating**, and **Standard Deviation** (read-only so simulations always use verified data).")
    with st.container(border=True):
        st.markdown("##### 2. Auto-Updating Weekly Power & Volatility Engine")
        st.write("• **Live Power & Pace Sync:** Automatically blends 85% Vegas market efficiency with 15% live TeamRankings venue-split offense/defense power rankings, pace, and red-zone/turnover regression.")
        st.write("• **Auto-Updating Weekly Standard Deviation:** Automatically pulls every completed game score from Week 1 through the Playoffs in the background to compute each team's live `STDEV.S` scoring volatility—zero manual code edits needed.")
        st.write("• **Mean-Preserving NFL Key Numbers:** Maps all 10,000 simulated outcomes onto realistic NFL football scores (3, 7, 10, 14, 17, 20, 24, 27...) using nearest-neighbor calibration so totals never suffer from upward rounding bias.")
    with st.container(border=True):
        st.markdown("##### 3. OT-Weighted Moneyline & Confidence Tiers")
        st.write("• **OT-Weighted Moneyline Hit %:** Resolves regulation ties using NFL overtime rules (~95% decided in OT, weighted by team strength and home-field edge) to produce accurate straight-up win probabilities and fair no-vig odds.")
        st.write("• **Confidence Tiers:** **Tier 1 (56.0%+)** Strong edge • **Tier 2 (53.5–55.9%)** Actionable lean above 52.4% (-110) break-even • **Tier 3 (<53.5%)** Pass.")
