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
        .block-container {
            max-width: 480px;
            padding-top: 0.9rem;
            padding-bottom: 2.2rem;
            padding-left: 0.85rem;
            padding-right: 0.85rem;
        }
        .app-header {
            background: linear-gradient(135deg, #0d1117 0%, #161b22 60%, #1c2536 100%);
            border: 1px solid #30363d;
            border-radius: 14px;
            padding: 14px 12px;
            text-align: center;
            margin-bottom: 0.75rem;
        }
        .app-title {
            font-size: 1.5rem;
            font-weight: 800;
            letter-spacing: -0.4px;
            color: #ffffff;
            margin: 0;
        }
        .app-sub {
            font-size: 0.76rem;
            color: #8b949e;
            margin-top: 3px;
        }
        .step-header {
            font-size: 0.74rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.85px;
            color: #58a6ff;
            margin-top: 0.95rem;
            margin-bottom: 0.4rem;
        }
        .stat-pill {
            background-color: #161b22;
            border: 1px solid #30363d;
            border-radius: 8px;
            padding: 5px 8px;
            font-size: 0.74rem;
            color: #c9d1d9;
            text-align: center;
            margin-top: -6px;
            margin-bottom: 8px;
        }
        .inj-card {
            background-color: #161b22;
            border: 1px solid #30363d;
            border-left: 3px solid #f0883e;
            border-radius: 8px;
            padding: 8px 10px;
            margin-top: -4px;
            margin-bottom: 10px;
            font-size: 0.78rem;
            line-height: 1.45;
            color: #e6edf3;
        }
        .inj-card-clean {
            background-color: #161b22;
            border: 1px solid #30363d;
            border-left: 3px solid #3fb950;
            border-radius: 8px;
            padding: 6px 10px;
            margin-top: -4px;
            margin-bottom: 10px;
            font-size: 0.76rem;
            color: #8b949e;
        }
        .status-out {
            color: #ff7b72;
            font-weight: 700;
        }
        .status-q {
            color: #d29922;
            font-weight: 700;
        }
        .hero-score {
            background: linear-gradient(135deg, #161b22 0%, #1b2432 100%);
            border: 1px solid #30363d;
            border-radius: 12px;
            padding: 14px 12px;
            text-align: center;
            margin-bottom: 10px;
        }
        .hero-label {
            font-size: 0.70rem;
            color: #8b949e;
            text-transform: uppercase;
            letter-spacing: 0.7px;
        }
        .hero-value {
            font-size: 1.32rem;
            font-weight: 800;
            color: #ffffff;
            margin-top: 3px;
        }
        .hero-sub {
            font-size: 0.77rem;
            color: #58a6ff;
            margin-top: 3px;
            font-weight: 600;
        }
        .metric-box {
            background-color: #161b22;
            border: 1px solid #30363d;
            border-radius: 10px;
            padding: 10px 8px;
            text-align: center;
            margin-bottom: 8px;
        }
        .metric-box-title {
            font-size: 0.69rem;
            color: #8b949e;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 4px;
        }
        .metric-box-row {
            font-size: 0.90rem;
            font-weight: 700;
            color: #f0f6fc;
            line-height: 1.45;
        }
        .tier1-card {
            background: linear-gradient(135deg, #0f291a 0%, #153823 100%);
            border: 1.5px solid #3fb950;
            box-shadow: 0 0 14px rgba(63, 185, 80, 0.22);
            border-radius: 12px;
            padding: 12px 13px;
            margin-bottom: 10px;
        }
        .tier2-card {
            background: linear-gradient(135deg, #272011 0%, #332914 100%);
            border: 1.5px solid #d29922;
            box-shadow: 0 0 12px rgba(210, 153, 34, 0.18);
            border-radius: 12px;
            padding: 12px 13px;
            margin-bottom: 10px;
        }
        .tier3-card {
            background-color: #161b22;
            border: 1px solid #30363d;
            border-radius: 12px;
            padding: 11px 13px;
            margin-bottom: 10px;
        }
        .tier-badge-1 {
            display: inline-block;
            background-color: #238636;
            color: #ffffff;
            font-size: 0.68rem;
            font-weight: 800;
            padding: 2px 8px;
            border-radius: 999px;
            letter-spacing: 0.5px;
            text-transform: uppercase;
        }
        .tier-badge-2 {
            display: inline-block;
            background-color: #9e6a03;
            color: #ffffff;
            font-size: 0.68rem;
            font-weight: 800;
            padding: 2px 8px;
            border-radius: 999px;
            letter-spacing: 0.5px;
            text-transform: uppercase;
        }
        .tier-badge-3 {
            display: inline-block;
            background-color: #30363d;
            color: #c9d1d9;
            font-size: 0.68rem;
            font-weight: 700;
            padding: 2px 8px;
            border-radius: 999px;
            letter-spacing: 0.5px;
            text-transform: uppercase;
        }
        .pick-title {
            font-size: 1.08rem;
            font-weight: 800;
            color: #ffffff;
            margin-top: 5px;
            margin-bottom: 3px;
        }
        .pick-metrics {
            font-size: 0.78rem;
            color: #c9d1d9;
            margin-bottom: 6px;
        }
        .pick-why {
            font-size: 0.78rem;
            color: #e6edf3;
            background-color: rgba(13, 17, 23, 0.55);
            border-radius: 7px;
            padding: 7px 9px;
            line-height: 1.42;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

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

ACTIVE_INJURY_STATUSES = {"out", "doubtful", "questionable"}

INJURY_OPTIONS = {
    "No injuries (0.0) - Full active roster": 0.0,
    "QB1 Out - Priced In (-1.5) - Line moved": -1.5,
    "QB1 Out - Not Priced In (-4.5) - Late scratch": -4.5,
    "Elite WR1 / RB1 Out (-1.5) - Top skill out": -1.5,
    "Multiple Key Starters Out (-3.0) - 3+ starters": -3.0,
    "Pass Rusher / CB1 Out (-1.0) - Defense starter": -1.0,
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


def evaluate_injury_auto_suggest(team_injuries: list):
    default_label = "No injuries (0.0) - Full active roster"
    if not team_injuries:
        return default_label, "Clean report"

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
            f"QB {qb_out[0]['Status']}: {names}",
        )
    if qb_q:
        names = ", ".join(p["Player"] for p in qb_q)
        return (
            "QB1 Out - Priced In (-1.5) - Line moved",
            f"QB Questionable: {names}",
        )
    if len(out_or_doubtful) >= 3:
        return (
            "Multiple Key Starters Out (-3.0) - 3+ starters",
            f"{len(out_or_doubtful)} Out/Doubtful",
        )
    if skill_out:
        names = ", ".join(f"{p['Player']} ({p['Pos']})" for p in skill_out[:2])
        return (
            "Elite WR1 / RB1 Out (-1.5) - Top skill out",
            f"Out/Doubtful: {names}",
        )
    if def_out:
        names = ", ".join(f"{p['Player']} ({p['Pos']})" for p in def_out[:2])
        return (
            "Pass Rusher / CB1 Out (-1.0) - Defense starter",
            f"Out/Doubtful: {names}",
        )

    return (
        default_label,
        f"{len(questionable)} Questionable",
    )


def render_inline_team_injuries(team_name: str, team_injuries: list, suggested_label: str, reason: str):
    if not team_injuries:
        st.markdown(
            f"<div class='inj-card-clean'>OK - <b>{team_name}:</b> No Out, Doubtful, or Questionable players</div>",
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

    short_preset = suggested_label.split(" - ")[0]
    players_html = "<br>".join(formatted_players)
    st.markdown(
        f"<div class='inj-card'>"
        f"<div style='color:#8b949e; font-size:0.72rem; margin-bottom:4px;'>Auto-pick: <b>{short_preset}</b> ({reason})</div>"
        f"{players_html}"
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
    away_spread,
    total_line,
    weather_adj,
    corr,
    away_inj_adj,
    home_inj_adj,
    away_backup_var,
    home_backup_var,
    n_sims=10000,
):
    home_spread = -away_spread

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
        + away_inj_adj
    )
    mean_home = (
        (VEGAS_WEIGHT * vegas_home)
        + ((1.0 - VEGAS_WEIGHT) * pwr_home * pace_factor)
        + home_rz_to
        + (weather_adj / 2.0)
        + home_inj_adj
    )

    std_away = away_stats["stdev"] * (1.15 if away_backup_var else 1.0)
    std_home = home_stats["stdev"] * (1.15 if home_backup_var else 1.0)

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
    away_inj_adj: float,
    home_inj_adj: float,
) -> str:
    reasons = []
    proj_margin_home = res["proj_margin"]
    home_spread = -meta["away_spread"]

    if market_type == "away_spread":
        proj_away_margin = -proj_margin_home
        cover_cushion = proj_away_margin + meta["away_spread"]
        reasons.append(
            f"Model projects <b>{meta['away']}</b> at <b>{proj_away_margin:+.1f}</b> vs. market spread <b>{meta['away_spread']:+.1f}</b> ({cover_cushion:+.1f} pt cover cushion)."
        )
        if a_st["off"] > h_st["def"]:
            reasons.append(
                f"{meta['away']} offense ({a_st['off']:.1f} PPG) holds an efficiency edge over {meta['home']} defense ({h_st['def']:.1f} PPG allowed)."
            )
        if home_inj_adj < away_inj_adj:
            reasons.append(
                f"{meta['home']} carries a heavier injury deduction ({home_inj_adj:+.1f} pts vs {away_inj_adj:+.1f} pts)."
            )
        elif away_inj_adj < 0:
            reasons.append(
                f"Simulations absorb {meta['away']}'s {away_inj_adj:+.1f} pt injury hit and still clear the number."
            )

    elif market_type == "home_spread":
        cover_cushion = proj_margin_home + home_spread
        reasons.append(
            f"Model projects <b>{meta['home']}</b> by <b>{proj_margin_home:+.1f}</b> vs. market spread <b>{home_spread:+.1f}</b> ({cover_cushion:+.1f} pt cover cushion + home field)."
        )
        if h_st["off"] > a_st["def"]:
            reasons.append(
                f"{meta['home']} offense ({h_st['off']:.1f} PPG) outpaces {meta['away']} defense ({a_st['def']:.1f} PPG allowed)."
            )
        if away_inj_adj < home_inj_adj:
            reasons.append(
                f"{meta['away']} is penalized {away_inj_adj:+.1f} pts for injuries compared to {home_inj_adj:+.1f} pts for {meta['home']}."
            )
        elif home_inj_adj < 0:
            reasons.append(
                f"Simulations absorb {meta['home']}'s {home_inj_adj:+.1f} pt injury hit and still cover."
            )

    elif market_type == "over":
        diff = res["proj_total"] - meta["total_line"]
        avg_pace = (a_st["pace"] + h_st["pace"]) / 2.0
        reasons.append(
            f"Simulated combined score averages <b>{res['proj_total']:.1f}</b>, clearing the <b>{meta['total_line']}</b> total by <b>{diff:+.1f} pts</b>."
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
            f"Simulated combined score averages <b>{res['proj_total']:.1f}</b>, landing <b>{diff:.1f} pts</b> below the <b>{meta['total_line']}</b> line."
        )
        if weather_adj < 0:
            reasons.append(
                f"Weather drag ({weather_adj:+.1f} pts) suppresses passing efficiency and long field goals."
            )
        if (away_inj_adj + home_inj_adj) < 0:
            reasons.append(
                f"Combined injury deductions ({away_inj_adj + home_inj_adj:+.1f} pts) trim expected offensive output."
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
            "Spread",
            "Total",
            "Proj Score",
            "Top Pick",
            "Win %",
            "Confidence Tier",
            "Actual Score",
            "Result",
        ]
    )

st.markdown(
    """
    <div class="app-header">
        <div class="app-title">🏈 Degen Edge Sim</div>
        <div class="app-sub">10,000-Trial NFL Monte Carlo | 85/15 Market & Power Model</div>
    </div>
    """,
    unsafe_allow_html=True,
)

team_stats = fetch_teamrankings_data()
injuries_data = fetch_nfl_injuries()

tab_sim, tab_log, tab_info = st.tabs(["🎲 Simulate", "📒 GameLog", "ℹ️ Info"])

with tab_sim:
    st.markdown("<div class='step-header'>1. Select Matchup</div>", unsafe_allow_html=True)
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

    st.markdown("<div class='step-header'>2. Enter Vegas Lines</div>", unsafe_allow_html=True)
    m1, m2 = st.columns(2)
    with m1:
        away_spread = st.number_input(
            f"{away_team} Spread",
            min_value=-30.0,
            max_value=30.0,
            value=2.5,
            step=0.5,
        )
    with m2:
        total_line = st.number_input(
            "Over / Under",
            min_value=25.0,
            max_value=75.0,
            value=48.5,
            step=0.5,
        )

    st.markdown("<div class='step-header'>3. Injuries & Adjustments</div>", unsafe_allow_html=True)

    away_full = ESPN_TEAM_MAP.get(away_team, away_team)
    home_full = ESPN_TEAM_MAP.get(home_team, home_team)
    away_inj_list = injuries_data.get(away_full, [])
    home_inj_list = injuries_data.get(home_full, [])

    suggested_away_inj, away_reason = evaluate_injury_auto_suggest(away_inj_list)
    suggested_home_inj, home_reason = evaluate_injury_auto_suggest(home_inj_list)

    inj_keys = list(INJURY_OPTIONS.keys())

    away_inj_label = st.selectbox(
        f"✈️ {away_team} Injury Adjustment",
        inj_keys,
        index=inj_keys.index(suggested_away_inj) if suggested_away_inj in inj_keys else 0,
        key=f"inj_away_{away_team}",
    )
    render_inline_team_injuries(away_team, away_inj_list, suggested_away_inj, away_reason)

    home_inj_label = st.selectbox(
        f"🏠 {home_team} Injury Adjustment",
        inj_keys,
        index=inj_keys.index(suggested_home_inj) if suggested_home_inj in inj_keys else 0,
        key=f"inj_home_{home_team}",
    )
    render_inline_team_injuries(home_team, home_inj_list, suggested_home_inj, home_reason)

    with st.expander("⚙️ Weather, Game Script & Backup QB", expanded=False):
        weather_label = st.selectbox("Weather / Wind", list(WEATHER_OPTIONS.keys()))
        script_label = st.selectbox("Game Script Correlation", list(SCRIPT_OPTIONS.keys()))
        b1, b2 = st.columns(2)
        with b1:
            away_backup_var = st.checkbox(f"{away_team} Backup QB (+15% SD)", value=False)
        with b2:
            home_backup_var = st.checkbox(f"{home_team} Backup QB (+15% SD)", value=False)

    if st.button("🚀 Run 10,000 Simulations", type="primary", use_container_width=True):
        w_adj = WEATHER_OPTIONS[weather_label]
        c_val = SCRIPT_OPTIONS[script_label]
        a_inj = INJURY_OPTIONS[away_inj_label]
        h_inj = INJURY_OPTIONS[home_inj_label]

        res = run_simulation(
            away_stats=a_st,
            home_stats=h_st,
            away_spread=away_spread,
            total_line=total_line,
            weather_adj=w_adj,
            corr=c_val,
            away_inj_adj=a_inj,
            home_inj_adj=h_inj,
            away_backup_var=away_backup_var,
            home_backup_var=home_backup_var,
        )
        st.session_state.last_sim = res
        st.session_state.last_meta = {
            "away": away_team,
            "home": home_team,
            "away_spread": away_spread,
            "total_line": total_line,
            "a_st": a_st,
            "h_st": h_st,
            "weather_adj": w_adj,
            "away_inj_adj": a_inj,
            "home_inj_adj": h_inj,
        }

    if "last_sim" in st.session_state:
        res = st.session_state.last_sim
        meta = st.session_state.last_meta
        home_spread = -meta["away_spread"]

        st.markdown("<div class='step-header'>4. Projected Score & Probabilities</div>", unsafe_allow_html=True)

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
                    <div class="metric-box-row">{meta['away']} ({meta['away_spread']:+.1f}): {res['away_cover']:.1f}%</div>
                    <div class="metric-box-row">{meta['home']} ({home_spread:+.1f}): {res['home_cover']:.1f}%</div>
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

        st.markdown("<div class='step-header'>5. Recommended Picks & Why</div>", unsafe_allow_html=True)

        candidates = [
            {
                "type": "away_spread",
                "label": f"{meta['away']} {meta['away_spread']:+.1f}",
                "prob": res["away_cover"],
            },
            {
                "type": "home_spread",
                "label": f"{meta['home']} {home_spread:+.1f}",
                "prob": res["home_cover"],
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
                away_inj_adj=meta["away_inj_adj"],
                home_inj_adj=meta["home_inj_adj"],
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
        st.bar_chart(chart_df, height=195)
        st.caption("52.4% Break-Even | 53.5% Tier 2 | 56.0%+ Tier 1")

        top_pick = ranked_picks[0]
        top_tier_label = get_tier_info(top_pick["prob"])[0]
        if st.button(f"➕ Log Top Pick ({top_pick['label']}) to GameLog", use_container_width=True):
            new_row = pd.DataFrame([{
                "Date": datetime.now().strftime("%Y-%m-%d"),
                "Matchup": f"{meta['away']} @ {meta['home']}",
                "Spread": f"{meta['home']} {home_spread:+.1f}",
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
    st.markdown("<div class='step-header'>Saved Picks & Results</div>", unsafe_allow_html=True)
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
    st.markdown("<div class='step-header'>How Degen Edge Sim Works</div>", unsafe_allow_html=True)
    st.markdown(
        """
        - **Fixed 85/15 Market & Power Blend:** Automatically blends 85% Vegas implied scores with 15% TeamRankings offensive/defensive efficiency, pace, red-zone TD %, and turnover margin.
        - **Inline Injury Filter:** Shows only **Out**, **Doubtful**, and **Questionable** players directly under each team's injury dropdown and auto-selects the matching adjustment.
        - **10,000 Correlated Sims:** Draws correlated scores snapped to NFL key numbers (`3, 7, 10, 14, 17, 20, 24, 27...`).
        - **Confidence Tiers:**
            - **🔥 Tier 1 (56.0%+):** Strong Play (+3.6% edge over -110 break-even).
            - **⚡ Tier 2 (53.5%-55.9%):** Value Edge.
            - **➖ Tier 3 (<53.5%):** Lean / Pass.
        """
    )
