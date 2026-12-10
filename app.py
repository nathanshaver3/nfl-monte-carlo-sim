import streamlit as st
import pandas as pd
import numpy as np
import requests
from datetime import datetime
from io import StringIO

# ==========================================
# PAGE CONFIG & COMPACT MOBILE LAYOUT
# ==========================================
st.set_page_config(
    page_title="Degen Edge Sim",
    page_icon="🏈",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    .block-container {
        max-width: 480px;
        padding-top: 0.9rem;
        padding-bottom: 1.5rem;
        padding-left: 0.75rem;
        padding-right: 0.75rem;
    }
    .metric-card {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 10px;
        padding: 10px;
        text-align: center;
        margin-bottom: 8px;
    }
    .metric-title {
        font-size: 0.72rem;
        color: #8b949e;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .metric-value {
        font-size: 1.15rem;
        font-weight: 700;
        color: #f0f6fc;
    }
    .inj-badge {
        background-color: #1c2128;
        border-left: 3px solid #f0883e;
        border-radius: 6px;
        padding: 6px 9px;
        margin-bottom: 6px;
        font-size: 0.82rem;
        line-height: 1.35;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# CONSTANTS & MAPPINGS
# ==========================================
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

ACTIVE_INJURY_STATUSES = {"out", "doubtful", "questionable"}

# Compact In-Dropdown Usage Cues
INJURY_OPTIONS = {
    "No injuries (0.0) — Full active roster": 0.0,
    "QB1 Out — Priced In (-1.5) — Line moved": -1.5,
    "QB1 Out — Not Priced In (-4.5) — Late scratch": -4.5,
    "Elite WR1 / RB1 Out (-1.5) — Top skill out": -1.5,
    "Multiple Key Starters Out (-3.0) — 3+ starters": -3.0,
    "Pass Rusher / CB1 Out (-1.0) — Defense starter": -1.0,
}

WEATHER_OPTIONS = {
    "Dome / Calm (<10 mph) — Neutral": 0.0,
    "Breezy / Light Rain (10–15 mph) — Slight drag": -1.5,
    "Windy / Rain / Snow (15–20 mph) — Run/FG impact": -3.0,
    "Severe Wind / Blizzard (20+ mph) — Heavy drag": -5.0,
}

SCRIPT_OPTIONS = {
    "Normal Game Play (+0.20) — Balanced flow": 0.20,
    "Shootout (+0.35) — High pace / pass heavy": 0.35,
    "Run Heavy / Clock Control (-0.15) — Fewer drives": -0.15,
    "Blowout 10+ Spread (-0.25) — Garbage time": -0.25,
}

KEY_NUMBERS = np.array([
    0, 3, 6, 7, 10, 13, 14, 17, 20, 21, 23, 24, 27, 28, 30, 31, 34, 35, 37, 38, 41, 42, 45
])

# ==========================================
# DATA FETCHING (TEAMRANKINGS & LIVE INJURIES)
# ==========================================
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
            # Filter strictly to Out, Doubtful, or Questionable (exclude IR / PUP / Active)
            if status.lower() not in ACTIVE_INJURY_STATUSES:
                continue
            athlete = item.get("athlete", {})
            details = item.get("details", {})
            injury_type = details.get("type", "")

            players.append({
                "Player": athlete.get("displayName", "Unknown"),
                "Pos": athlete.get("position", {}).get("abbreviation", "-"),
                "Status": status,
                "Injury": injury_type if injury_type else "-",
            })
        injuries_by_team[team_name] = players
    return injuries_by_team


def evaluate_injury_auto_suggest(team_injuries: list):
    """Analyzes Out/Doubtful/Questionable players and suggests the matching preset."""
    default_label = "No injuries (0.0) — Full active roster"
    if not team_injuries:
        return default_label, "No Out/Doubtful/Questionable players."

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
            "QB1 Out — Priced In (-1.5) — Line moved",
            f"QB {qb_out[0]['Status']} ({names})"
        )
    if qb_q:
        names = ", ".join(p["Player"] for p in qb_q)
        return (
            "QB1 Out — Priced In (-1.5) — Line moved",
            f"QB Questionable ({names})"
        )
    if len(out_or_doubtful) >= 3:
        return (
            "Multiple Key Starters Out (-3.0) — 3+ starters",
            f"{len(out_or_doubtful)} players Out/Doubtful"
        )
    if skill_out:
        names = ", ".join(f"{p['Player']} ({p['Pos']})" for p in skill_out[:2])
        return (
            "Elite WR1 / RB1 Out (-1.5) — Top skill out",
            f"Out/Doubtful: {names}"
        )
    if def_out:
        names = ", ".join(f"{p['Player']} ({p['Pos']})" for p in def_out[:2])
        return (
            "Pass Rusher / CB1 Out (-1.0) — Defense starter",
            f"Out/Doubtful: {names}"
        )

    return (
        default_label,
        f"{len(questionable)} Questionable — verify actives"
    )


def render_compact_injury_window(away_team: str, home_team: str):
    injuries_data = fetch_nfl_injuries()
    away_full = ESPN_TEAM_MAP.get(away_team, away_team)
    home_full = ESPN_TEAM_MAP.get(home_team, home_team)

    away_list = injuries_data.get(away_full, [])
    home_list = injuries_data.get(home_full, [])

    away_preset, away_reason = evaluate_injury_auto_suggest(away_list)
    home_preset, home_reason = evaluate_injury_auto_suggest(home_list)

    total_flagged = len(away_list) + len(home_list)
    header = f"🏥 Injury Report ({total_flagged} Out/Doubtful/Q)"

    with st.expander(header, expanded=(total_flagged > 0)):
        if not injuries_data:
            st.caption("Live injury feed unavailable.")
            return away_preset, home_preset

        for label, team_name, team_injuries, preset, reason in [
            ("Away", away_team, away_list, away_preset, away_reason),
            ("Home", home_team, home_list, home_preset, home_reason),
        ]:
            short_preset = preset.split(" — ")[0]
            if not team_injuries:
                st.caption(f"**{label} ({team_name}):** None reported")
            else:
                items_str = " • ".join(
                    f"**{p['Player']}** ({p['Pos']} – {p['Status']})"
                    for p in team_injuries
                )
                st.markdown(
                    f"<div class='inj-badge'><b>{label}: {team_name}</b> → <i>{short_preset}</i> ({reason})<br>{items_str}</div>",
                    unsafe_allow_html=True
                )

    return away_preset, home_preset


# ==========================================
# MONTE CARLO ENGINE
# ==========================================
def snap_to_key_number(scores: np.ndarray) -> np.ndarray:
    diffs = np.abs(scores[:, None] - KEY_NUMBERS[None, :])
    nearest_idx = np.argmin(diffs, axis=1)
    snapped = KEY_NUMBERS[nearest_idx]
    return np.where(diffs[np.arange(len(scores)), nearest_idx] <= 1.15, snapped, np.round(scores))


def run_simulation(
    away_stats, home_stats, away_spread, total_line,
    vegas_weight, weather_adj, corr, away_inj_adj, home_inj_adj,
    away_backup_var, home_backup_var, n_sims=10000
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
        (vegas_weight * vegas_away)
        + ((1.0 - vegas_weight) * pwr_away * pace_factor)
        + away_rz_to
        + (weather_adj / 2.0)
        + away_inj_adj
    )
    mean_home = (
        (vegas_weight * vegas_home)
        + ((1.0 - vegas_weight) * pwr_home * pace_factor)
        + home_rz_to
        + (weather_adj / 2.0)
        + home_inj_adj
    )

    std_away = away_stats["stdev"] * (1.15 if away_backup_var else 1.0)
    std_home = home_stats["stdev"] * (1.15 if home_backup_var else 1.0)

    cov = np.array([
        [std_away ** 2, corr * std_away * std_home],
        [corr * std_away * std_home, std_home ** 2]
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
    else:
        odds = round(((1.0 - p) / p) * 100)
        return f"+{odds}"


def get_confidence_tier(prob_pct: float) -> str:
    if prob_pct >= 56.0:
        return "Tier 1 (56%+)"
    elif prob_pct >= 53.5:
        return "Tier 2 (53.5–55.9%)"
    return "Tier 3 (<53.5%)"


# ==========================================
# SESSION STATE FOR GAMELOG
# ==========================================
if "game_log" not in st.session_state:
    st.session_state.game_log = pd.DataFrame(columns=[
        "Date", "Matchup", "Spread", "Total", "Proj Score",
        "Top Pick", "Win %", "Confidence Tier", "Actual Score", "Result"
    ])

# ==========================================
# COMPACT MOBILE HEADER & TABS
# ==========================================
st.markdown("### 🏈 Degen Edge Sim")

team_stats = fetch_teamrankings_data()

tab_sim, tab_log, tab_info = st.tabs(["🎲 Simulate", "📒 GameLog", "ℹ️ Info"])

with tab_sim:
    # Compact Team Selectors
    col_a, col_h = st.columns(2)
    with col_a:
        away_team = st.selectbox("✈️ Away", TEAMS, index=TEAMS.index("Kansas City"))
        a_st = team_stats[away_team]
        st.caption(f"Off {a_st['off']:.1f} | Def {a_st['def']:.1f}")
    with col_h:
        home_team = st.selectbox("🏠 Home", TEAMS, index=TEAMS.index("Buffalo"))
        h_st = team_stats[home_team]
        st.caption(f"Off {h_st['off']:.1f} | Def {h_st['def']:.1f}")

    # Compact Injury Window (Out / Doubtful / Questionable only)
    suggested_away_inj, suggested_home_inj = render_compact_injury_window(away_team, home_team)

    # Centered Side-by-Side Spread & Total Inputs
    m1, m2 = st.columns(2)
    with m1:
        away_spread = st.number_input(
            f"{away_team} Spread",
            min_value=-30.0, max_value=30.0, value=2.5, step=0.5
        )
    with m2:
        total_line = st.number_input(
            "O/U Total",
            min_value=25.0, max_value=75.0, value=48.5, step=0.5
        )

    # Situational & Injury Controls
    with st.expander("⚙️ Weather, Script & Injuries", expanded=False):
        weather_label = st.selectbox("Weather / Wind", list(WEATHER_OPTIONS.keys()))
        script_label = st.selectbox("Game Script", list(SCRIPT_OPTIONS.keys()))

        inj_keys = list(INJURY_OPTIONS.keys())
        away_inj_label = st.selectbox(
            f"{away_team} Injury Adj",
            inj_keys,
            index=inj_keys.index(suggested_away_inj) if suggested_away_inj in inj_keys else 0,
            key=f"inj_away_{away_team}"
        )
        away_backup_var = st.checkbox(f"{away_team} Backup QB (+15% StDev)", value=False)

        home_inj_label = st.selectbox(
            f"{home_team} Injury Adj",
            inj_keys,
            index=inj_keys.index(suggested_home_inj) if suggested_home_inj in inj_keys else 0,
            key=f"inj_home_{home_team}"
        )
        home_backup_var = st.checkbox(f"{home_team} Backup QB (+15% StDev)", value=False)

        vegas_weight = st.slider("Market Weight (% Vegas)", 0.50, 1.00, 0.85, 0.05)

    # Run Simulation Button
    if st.button("🚀 Run 10,000 Sims", type="primary", use_container_width=True):
        res = run_simulation(
            away_stats=a_st,
            home_stats=h_st,
            away_spread=away_spread,
            total_line=total_line,
            vegas_weight=vegas_weight,
            weather_adj=WEATHER_OPTIONS[weather_label],
            corr=SCRIPT_OPTIONS[script_label],
            away_inj_adj=INJURY_OPTIONS[away_inj_label],
            home_inj_adj=INJURY_OPTIONS[home_inj_label],
            away_backup_var=away_backup_var,
            home_backup_var=home_backup_var,
        )
        st.session_state.last_sim = res
        st.session_state.last_meta = {
            "away": away_team, "home": home_team,
            "away_spread": away_spread, "total_line": total_line
        }

    # Display Results
    if "last_sim" in st.session_state:
        res = st.session_state.last_sim
        meta = st.session_state.last_meta
        home_spread = -meta["away_spread"]

        # Projected Score Card
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Projected Score (Total: {res['proj_total']:.1f})</div>
            <div class="metric-value">{meta['away']} {res['proj_away']:.1f} — {meta['home']} {res['proj_home']:.1f}</div>
        </div>
        """, unsafe_allow_html=True)

        # Spread & Total Side-by-Side
        r1, r2 = st.columns(2)
        with r1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Spread Cover %</div>
                <div class="metric-value">{meta['away']} ({meta['away_spread']:+.1f}): {res['away_cover']:.1f}%<br>
                {meta['home']} ({home_spread:+.1f}): {res['home_cover']:.1f}%</div>
            </div>
            """, unsafe_allow_html=True)
        with r2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Total ({meta['total_line']})</div>
                <div class="metric-value">Over: {res['over_prob']:.1f}%<br>Under: {res['under_prob']:.1f}%</div>
            </div>
            """, unsafe_allow_html=True)

        # Moneyline & Fair Odds
        st.caption(
            f"**ML Win %:** {meta['away']} **{res['away_ml']:.1f}%** ({prob_to_american_odds(res['away_ml'])})  •  "
            f"{meta['home']} **{res['home_ml']:.1f}%** ({prob_to_american_odds(res['home_ml'])})"
        )

        # Best Edge & Why This Pick Summary
        candidates = [
            (f"{meta['away']} {meta['away_spread']:+.1f}", res["away_cover"]),
            (f"{meta['home']} {home_spread:+.1f}", res["home_cover"]),
            (f"Over {meta['total_line']}", res["over_prob"]),
            (f"Under {meta['total_line']}", res["under_prob"]),
        ]
        best_pick, best_prob = max(candidates, key=lambda x: x[1])
        tier = get_confidence_tier(best_prob)
        edge_vs_be = best_prob - 52.4

        why_lines = [
            f"- **Top Play:** **{best_pick}** at **{best_prob:.1f}%** ({tier})",
            f"- **Edge vs. -110 (52.4%):** **{edge_vs_be:+.1f}%**",
            f"- **Total Diff:** **{res['proj_total'] - meta['total_line']:+.1f} pts** vs. {meta['total_line']}",
        ]
        st.markdown("#### 🧠 Why This Pick?")
        st.markdown("\n".join(why_lines))

        # Probability Bar Chart
        chart_df = pd.DataFrame({
            "Market": [c[0] for c in candidates],
            "Win %": [c[1] for c in candidates],
        }).set_index("Market")
        st.bar_chart(chart_df, height=210)
        st.caption("52.4% = Break-Even | 53.5% = Tier 2 | 56.0%+ = Tier 1")

        # Log Game Button
        if st.button("➕ Log Pick to GameLog", use_container_width=True):
            new_row = pd.DataFrame([{
                "Date": datetime.now().strftime("%Y-%m-%d"),
                "Matchup": f"{meta['away']} @ {meta['home']}",
                "Spread": f"{meta['home']} {home_spread:+.1f}",
                "Total": meta["total_line"],
                "Proj Score": f"{res['proj_away']:.1f}-{res['proj_home']:.1f}",
                "Top Pick": best_pick,
                "Win %": round(best_prob, 1),
                "Confidence Tier": tier,
                "Actual Score": "",
                "Result": "PENDING"
            }])
            st.session_state.game_log = pd.concat([st.session_state.game_log, new_row], ignore_index=True)
            st.success(f"Logged **{best_pick}** ({tier})!")

with tab_log:
    st.subheader("📒 GameLog")
    edited_df = st.data_editor(
        st.session_state.game_log,
        num_rows="dynamic",
        use_container_width=True,
        key="gamelog_editor"
    )
    st.session_state.game_log = edited_df

    csv_data = edited_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download CSV",
        data=csv_data,
        file_name=f"degen_edge_gamelog_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv",
        use_container_width=True
    )

with tab_info:
    st.subheader("ℹ️ How It Works")
    st.markdown("""
    - **85/15 Blend:** Combines Vegas implied scores with TeamRankings efficiency, pace, red-zone TD %, and turnover margin.
    - **Live Injury Filter:** Shows only **Out**, **Doubtful**, and **Questionable** players and auto-selects the matching injury preset.
    - **10,000 Sims:** Correlated draws snapped to NFL key numbers (`3, 7, 10, 14, 17, 20, 24, 27...`).
    - **Tiers:** **Tier 1 (56%+)**, **Tier 2 (53.5–55.9%)**, **Tier 3 (<53.5%)**.
    """)
