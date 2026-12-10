import streamlit as st
import pandas as pd
import numpy as np
import requests
from datetime import datetime
from bs4 import BeautifulSoup

# ==========================================
# PAGE CONFIG & MOBILE STYLING
# ==========================================
st.set_page_config(
    page_title="Degen Edge Sim | NFL Monte Carlo",
    page_icon="🏈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }
    .metric-card {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 10px;
        padding: 14px;
        text-align: center;
        margin-bottom: 10px;
    }
    .metric-title {
        font-size: 0.82rem;
        color: #8b949e;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .metric-value {
        font-size: 1.45rem;
        font-weight: 700;
        color: #f0f6fc;
    }
    .tier-1 { color: #3fb950; font-weight: bold; }
    .tier-2 { color: #d29922; font-weight: bold; }
    .tier-3 { color: #8b949e; }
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

# Compact In-Dropdown Usage Cues
INJURY_OPTIONS = {
    "No injuries (0.0) — Full active roster": 0.0,
    "QB1 Out — Priced In (-1.5) — Line already moved": -1.5,
    "QB1 Out — Not Priced In (-4.5) — Late scratch / unadjusted": -4.5,
    "Elite WR1 / RB1 Out (-1.5) — Top skill starter out": -1.5,
    "Multiple Key Starters Out (-3.0) — 3+ starters / OL cluster": -3.0,
    "Pass Rusher / CB1 Out (-1.0) — Key defensive starter out": -1.0,
}

WEATHER_OPTIONS = {
    "Dome / Calm (<10 mph) — Neutral conditions": 0.0,
    "Breezy / Light Rain (10–15 mph) — Slight passing drag": -1.5,
    "Windy / Rain / Snow (15–20 mph) — Run-heavy / FG impact": -3.0,
    "Severe Wind / Blizzard (20+ mph) — Major scoring suppression": -5.0,
}

SCRIPT_OPTIONS = {
    "Normal Game Play (+0.20) — Standard balanced flow": 0.20,
    "Shootout (+0.35) — High pace, trailing team passes": 0.35,
    "Run Heavy / Clock Control (-0.15) — Burn clock, fewer drives": -0.15,
    "Blowout 10+ Spread (-0.25) — Garbage time / backups late": -0.25,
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
            soup = BeautifulSoup(resp.text, "html.parser")
            table = soup.find("table")
            if not table:
                continue
            for row in table.find_all("tr")[1:]:
                cols = [c.get_text(strip=True) for c in row.find_all("td")]
                if len(cols) >= 3:
                    team_raw = cols[1]
                    if team_raw in stats:
                        val_str = cols[2].replace("%", "").replace("+", "")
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
            athlete = item.get("athlete", {})
            status = item.get("status", "Unknown")
            details = item.get("details", {})
            injury_type = details.get("type", "")
            comment = item.get("shortComment", "")

            players.append({
                "Player": athlete.get("displayName", "Unknown"),
                "Pos": athlete.get("position", {}).get("abbreviation", "-"),
                "Status": status,
                "Injury": injury_type if injury_type else "-",
                "Note": comment
            })
        injuries_by_team[team_name] = players
    return injuries_by_team


def evaluate_injury_auto_suggest(team_injuries: list):
    """Analyzes live injuries for a team and suggests the matching injury preset."""
    default_label = "No injuries (0.0) — Full active roster"
    if not team_injuries:
        return default_label, "No reported injuries on active report."

    active_flags = [
        p for p in team_injuries
        if str(p.get("Status", "")).lower() in ("out", "doubtful", "questionable", "injured reserve")
    ]
    if not active_flags:
        return default_label, "No Out/Doubtful/Questionable designations."

    out_or_doubtful = [
        p for p in active_flags
        if str(p.get("Status", "")).lower() in ("out", "doubtful")
    ]
    questionable = [
        p for p in active_flags
        if str(p.get("Status", "")).lower() == "questionable"
    ]

    qb_out = [p for p in out_or_doubtful if p.get("Pos") == "QB"]
    qb_q = [p for p in questionable if p.get("Pos") == "QB"]
    skill_out = [p for p in out_or_doubtful if p.get("Pos") in ("WR", "RB", "TE")]
    def_out = [p for p in out_or_doubtful if p.get("Pos") in ("DE", "EDGE", "LB", "CB", "S", "DT")]

    if qb_out:
        names = ", ".join(p["Player"] for p in qb_out)
        return (
            "QB1 Out — Priced In (-1.5) — Line already moved",
            f"QB Out/Doubtful ({names}) — use -1.5 if baked into line, or -4.5 if late/unpriced."
        )
    if qb_q:
        names = ", ".join(p["Player"] for p in qb_q)
        return (
            "QB1 Out — Priced In (-1.5) — Line already moved",
            f"QB Questionable ({names}) — monitor status; consider -1.5 if limited/out."
        )
    if len(out_or_doubtful) >= 3:
        return (
            "Multiple Key Starters Out (-3.0) — 3+ starters / OL cluster",
            f"{len(out_or_doubtful)} players listed Out/Doubtful — review if 3+ starters are missing."
        )
    if skill_out:
        names = ", ".join(f"{p['Player']} ({p['Pos']})" for p in skill_out[:2])
        return (
            "Elite WR1 / RB1 Out (-1.5) — Top skill starter out",
            f"Skill player(s) Out/Doubtful: {names}."
        )
    if def_out:
        names = ", ".join(f"{p['Player']} ({p['Pos']})" for p in def_out[:2])
        return (
            "Pass Rusher / CB1 Out (-1.0) — Key defensive starter out",
            f"Defender(s) Out/Doubtful: {names}."
        )

    return (
        default_label,
        f"{len(questionable)} Questionable player(s) listed — verify pregame actives."
    )


def render_injury_window(away_team: str, home_team: str):
    injuries_data = fetch_nfl_injuries()
    away_full = ESPN_TEAM_MAP.get(away_team, away_team)
    home_full = ESPN_TEAM_MAP.get(home_team, home_team)

    away_list = injuries_data.get(away_full, [])
    home_list = injuries_data.get(home_full, [])

    away_preset, away_reason = evaluate_injury_auto_suggest(away_list)
    home_preset, home_reason = evaluate_injury_auto_suggest(home_list)

    with st.expander(f"🏥 Live Injury Report & Auto-Suggest: {away_team} @ {home_team}", expanded=True):
        if not injuries_data:
            st.caption("Unable to reach live ESPN injury feed right now.")
            return away_preset, home_preset

        c1, c2 = st.columns(2)
        for col, label, team_name, team_injuries, preset, reason in [
            (c1, "Away", away_team, away_list, away_preset, away_reason),
            (c2, "Home", home_team, home_list, home_preset, home_reason),
        ]:
            with col:
                st.markdown(f"**{label}: {team_name}**")
                short_preset = preset.split(" — ")[0] if " — " in preset else preset
                if not preset.startswith("No injuries"):
                    st.info(f"💡 **Suggested:** `{short_preset}` — {reason}")
                else:
                    st.caption(f"✅ **Suggested:** `{short_preset}` — {reason}")

                if not team_injuries:
                    st.caption("No reported injuries.")
                else:
                    df = pd.DataFrame(team_injuries)[["Player", "Pos", "Status", "Injury"]]
                    st.dataframe(df, use_container_width=True, hide_index=True)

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

    # Vegas Implied Totals
    vegas_away = (total_line / 2.0) - (away_spread / 2.0)
    vegas_home = (total_line / 2.0) - (home_spread / 2.0)

    # Power Rating Projections
    pwr_away = (away_stats["off"] + home_stats["def"]) / 2.0
    pwr_home = ((home_stats["off"] + away_stats["def"]) / 2.0) + 1.5  # HFA

    # Situational Pace, Red Zone & Turnover Regression
    avg_pace = (away_stats["pace"] + home_stats["pace"]) / 2.0
    pace_factor = 27.5 / max(avg_pace, 22.0)

    away_rz_to = ((0.565 - away_stats["rz"]) * 3.5) + ((-away_stats["to"]) * 0.75)
    home_rz_to = ((0.565 - home_stats["rz"]) * 3.5) + ((-home_stats["to"]) * 0.75)

    # Blended Mean Scores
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

    # Correlated Normal Draws
    cov = np.array([
        [std_away ** 2, corr * std_away * std_home],
        [corr * std_away * std_home, std_home ** 2]
    ])
    rng = np.random.default_rng()
    draws = rng.multivariate_normal([mean_away, mean_home], cov, size=n_sims)

    away_scores = snap_to_key_number(np.clip(draws[:, 0], 0, 70))
    home_scores = snap_to_key_number(np.clip(draws[:, 1], 0, 70))

    margins = home_scores - away_scores  # Positive = Home wins by X
    totals = away_scores + home_scores

    # Spread Cover Probabilities (Home Spread = -away_spread)
    home_cover = np.mean((margins + home_spread) > 0) * 100
    away_cover = np.mean((-margins + away_spread) > 0) * 100

    # Total Probabilities
    over_prob = np.mean(totals > total_line) * 100
    under_prob = np.mean(totals < total_line) * 100

    # Moneyline Win % (splitting ties)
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
        "away_scores": away_scores,
        "home_scores": home_scores,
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
# APP HEADER & TABS
# ==========================================
st.title("🏈 Degen Edge Sim")
st.caption("10,000-Trial NFL Monte Carlo Simulator • Live TeamRankings & ESPN Injury Feed")

team_stats = fetch_teamrankings_data()

tab_sim, tab_log, tab_info = st.tabs(["🎲 Simulate", "📒 GameLog", "ℹ️ How It Works"])

with tab_sim:
    # Team Selectors
    col_a, col_h = st.columns(2)
    with col_a:
        away_team = st.selectbox("✈️ Away Team", TEAMS, index=TEAMS.index("Kansas City"))
        a_st = team_stats[away_team]
        st.caption(f"Off: **{a_st['off']:.1f}** | Def: **{a_st['def']:.1f}** | StDev: **{a_st['stdev']:.1f}**")
    with col_h:
        home_team = st.selectbox("🏠 Home Team", TEAMS, index=TEAMS.index("Buffalo"))
        h_st = team_stats[home_team]
        st.caption(f"Off: **{h_st['off']:.1f}** | Def: **{h_st['def']:.1f}** | StDev: **{h_st['stdev']:.1f}**")

    # Live Injury Window + Auto-Suggest
    suggested_away_inj, suggested_home_inj = render_injury_window(away_team, home_team)

    # Centered Market Lines
    st.markdown("---")
    m1, m2 = st.columns(2)
    with m1:
        away_spread = st.number_input(
            f"{away_team} Spread (e.g. -3.5 or +3.5)",
            min_value=-30.0, max_value=30.0, value=2.5, step=0.5
        )
    with m2:
        total_line = st.number_input(
            "Over / Under Total",
            min_value=25.0, max_value=75.0, value=48.5, step=0.5
        )

    # Situational & Injury Controls with Compact In-Dropdown Usage Cues
    with st.expander("⚙️ Matchup, Weather & Injury Adjustments", expanded=True):
        c_w, c_s = st.columns(2)
        with c_w:
            weather_label = st.selectbox(
                "Weather / Wind",
                list(WEATHER_OPTIONS.keys()),
                help="Adjusts expected scoring based on wind speed and precipitation."
            )
        with c_s:
            script_label = st.selectbox(
                "Game Script Correlation",
                list(SCRIPT_OPTIONS.keys()),
                help="Controls how closely Away and Home scores move together across 10,000 trials."
            )

        inj_keys = list(INJURY_OPTIONS.keys())
        i1, i2 = st.columns(2)
        with i1:
            away_inj_label = st.selectbox(
                f"{away_team} Injury Adj",
                inj_keys,
                index=inj_keys.index(suggested_away_inj) if suggested_away_inj in inj_keys else 0,
                key=f"inj_away_{away_team}",
                help="Auto-suggested from ESPN live report; override anytime if a scratch isn't priced into the spread."
            )
            away_backup_var = st.checkbox(
                f"{away_team} Backup QB Volatility (+15% StDev)",
                value=False,
                help="Widens score variance by 15% when an unproven backup QB starts."
            )
        with i2:
            home_inj_label = st.selectbox(
                f"{home_team} Injury Adj",
                inj_keys,
                index=inj_keys.index(suggested_home_inj) if suggested_home_inj in inj_keys else 0,
                key=f"inj_home_{home_team}",
                help="Auto-suggested from ESPN live report; override anytime if a scratch isn't priced into the spread."
            )
            home_backup_var = st.checkbox(
                f"{home_team} Backup QB Volatility (+15% StDev)",
                value=False,
                help="Widens score variance by 15% when an unproven backup QB starts."
            )

        vegas_weight = st.slider(
            "Market vs. Power Rating Weight (% Vegas)",
            0.50, 1.00, 0.85, 0.05,
            help="Default 0.85 blends 85% Vegas implied score with 15% TeamRankings power rating."
        )

    # Run Simulation Button
    if st.button("🚀 Run 10,000 Simulations", type="primary", use_container_width=True):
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

        st.markdown("### 📊 Simulation Results")
        r1, r2, r3 = st.columns(3)
        with r1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Projected Score</div>
                <div class="metric-value">{meta['away']} {res['proj_away']:.1f} — {meta['home']} {res['proj_home']:.1f}</div>
            </div>
            """, unsafe_allow_html=True)
        with r2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Spread Cover %</div>
                <div class="metric-value">{meta['away']} ({meta['away_spread']:+.1f}): {res['away_cover']:.1f}%<br>
                {meta['home']} ({home_spread:+.1f}): {res['home_cover']:.1f}%</div>
            </div>
            """, unsafe_allow_html=True)
        with r3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Total ({meta['total_line']})</div>
                <div class="metric-value">Over: {res['over_prob']:.1f}%<br>Under: {res['under_prob']:.1f}%</div>
            </div>
            """, unsafe_allow_html=True)

        # Moneyline & Fair Odds
        ml1, ml2 = st.columns(2)
        with ml1:
            st.info(f"**{meta['away']} ML:** {res['away_ml']:.1f}% (Fair Odds: **{prob_to_american_odds(res['away_ml'])}**)")
        with ml2:
            st.info(f"**{meta['home']} ML:** {res['home_ml']:.1f}% (Fair Odds: **{prob_to_american_odds(res['home_ml'])}**)")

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
            f"- **Top Model Play:** **{best_pick}** at **{best_prob:.1f}%** ({tier})",
            f"- **Edge vs. -110 Break-Even (52.4%):** **{edge_vs_be:+.1f}%**",
            f"- **Projected Total vs. Market:** **{res['proj_total']:.1f}** vs. **{meta['total_line']}** ({res['proj_total'] - meta['total_line']:+.1f} pts)",
        ]
        st.markdown("#### 🧠 Why This Pick?")
        st.markdown("\n".join(why_lines))

        # Probability Bar Chart vs Break-Even & Tier 1 Thresholds
        chart_df = pd.DataFrame({
            "Market": [c[0] for c in candidates],
            "Win %": [c[1] for c in candidates],
        }).set_index("Market")
        st.bar_chart(chart_df)
        st.caption("Reference thresholds: **52.4%** = -110 Break-Even | **53.5%** = Tier 2 | **56.0%+** = Tier 1")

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
            st.success(f"Logged **{best_pick}** ({tier}) to GameLog!")

with tab_log:
    st.subheader("📒 Simulation GameLog")
    edited_df = st.data_editor(
        st.session_state.game_log,
        num_rows="dynamic",
        use_container_width=True,
        key="gamelog_editor"
    )
    st.session_state.game_log = edited_df

    csv_data = edited_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download GameLog CSV",
        data=csv_data,
        file_name=f"degen_edge_gamelog_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv",
        use_container_width=True
    )

with tab_info:
    st.subheader("ℹ️ How Degen Edge Sim Works")
    st.markdown("""
    - **85/15 Market & Power Blend:** Combines Vegas implied team totals with TeamRankings offensive/defensive efficiency, pace (seconds per play), red-zone TD regression, and turnover margin regression.
    - **Live Injury Window & Auto-Suggest:** Pulls live ESPN NFL injury designations for the selected Away and Home teams and automatically pre-selects the matching injury point adjustment (`0.0` to `-4.5`).
    - **10,000 Correlated Trials:** Simulates correlated score distributions (`Normal`, `Shootout`, `Run Heavy`, or `Blowout`) and snaps scores within 1.15 points of NFL key numbers (`3, 7, 10, 14, 17, 20, 24, 27...`).
    - **Confidence Tiers:**
        - **Tier 1 (56.0%+):** Highest conviction edge (+3.6% over -110 break-even).
        - **Tier 2 (53.5%–55.9%):** Solid value edge.
        - **Tier 3 (<53.5%):** Pass / lean only.
    """)
