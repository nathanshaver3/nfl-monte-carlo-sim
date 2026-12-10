import streamlit as st
import numpy as np
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="NFL Monte Carlo Simulator", page_icon="🏈", layout="centered")

TEAMS = [
    "Arizona", "Atlanta", "Baltimore", "Buffalo", "Carolina", "Chicago",
    "Cincinnati", "Cleveland", "Dallas", "Denver", "Detroit", "Green Bay",
    "Houston", "Indianapolis", "Jacksonville", "Kansas City", "Las Vegas",
    "LA Chargers", "LA Rams", "Miami", "Minnesota", "New England",
    "New Orleans", "NY Giants", "NY Jets", "Philadelphia", "Pittsburgh",
    "San Francisco", "Seattle", "Tampa Bay", "Tennessee", "Washington"
]

SCOREMAP_UPPER = np.array([0,2,3,6,7,9,10,12,13,14,16,17,19,20,21,23,24,26,27,28,30,31,33,34,35,37,38,41,42,45,48,51,999], dtype=float)
SCOREMAP_VAL = np.array([0,2,3,6,7,9,10,12,13,14,16,17,19,20,21,23,24,26,27,28,30,31,33,34,35,37,38,41,42,45,48,51,55])

def map_to_nfl_score(raw_scores):
    idx = np.clip(np.searchsorted(SCOREMAP_UPPER, raw_scores, side="left"), 0, len(SCOREMAP_VAL) - 1)
    return SCOREMAP_VAL[idx]

if "gamelog" not in st.session_state:
    st.session_state.gamelog = pd.DataFrame(columns=[
        "Date", "Matchup", "Vegas Spread", "Sim Spread", "Spread Edge",
        "Vegas Total", "Sim Total", "Total Edge", "Away Win %", "Home Win %",
        "Away Cover %", "Home Cover %", "Over %", "Under %",
        "Best Play", "Confidence Tier", "Hit Prob %"
    ])

if "sim_results" not in st.session_state:
    st.session_state.sim_results = None

c_t, c_r = st.columns([4, 1])
with c_t:
    st.title("🏈 NFL Monte Carlo Sim")
with c_r:
    st.write("")
    if st.button("🔄 Reset", use_container_width=True):
        st.session_state.sim_results = None
        st.rerun()

st.subheader("1. Matchup & Vegas Lines")
c1, c2 = st.columns(2)
away_team = c1.selectbox("Away Team", TEAMS, index=15)
home_team = c2.selectbox("Home Team", TEAMS, index=18)

c3, c4 = st.columns(2)
home_spread = c3.number_input("Home Spread (e.g. -3.5)", value=-3.0, step=0.5, format="%.1f")
ou_total = c4.number_input("O/U Total", value=47.5, step=0.5, format="%.1f")

away_spread = -home_spread
away_vegas_pts = (ou_total / 2.0) - (away_spread / 2.0)
home_vegas_pts = (ou_total / 2.0) - (home_spread / 2.0)
st.caption(f"**Vegas Implied:** {away_team} ({away_spread:+.1f}): **{away_vegas_pts:.1f}** | {home_team} ({home_spread:+.1f}): **{home_vegas_pts:.1f}**")

with st.expander("⚙️ Power Ratings, Pace, Weather & Injuries", expanded=True):
    p1, p2 = st.columns(2)
    away_pwr = p1.number_input(f"{away_team} Power Pts", value=away_vegas_pts, step=0.5, format="%.1f")
    away_sd = p1.number_input(f"{away_team} Base Std Dev", value=9.8, step=0.1, format="%.1f")
    home_pwr = p2.number_input(f"{home_team} Power Pts", value=home_vegas_pts, step=0.5, format="%.1f")
    home_sd = p2.number_input(f"{home_team} Base Std Dev", value=9.8, step=0.1, format="%.1f")

    vegas_weight = st.slider("Vegas Weight (B10)", 0.0, 1.0, 0.85, 0.05)

    w1, w2 = st.columns(2)
    wind_map = {0.0: "Dome / Calm (0.0)", -1.0: "12-15 mph Breeze (-1.0)", -2.5: "16-20 mph Windy (-2.5)", -4.5: "20+ mph / Snow (-4.5)"}
    wind_mph = w1.selectbox("Wind / Weather (B28)", options=list(wind_map.keys()), format_func=lambda x: wind_map[x])
    script_map = {0.20: "Normal Game Play (+0.20)", 0.35: "Shootout (+0.35)", -0.15: "Run Heavy (-0.15)", -0.25: "Blowout 10+ (-0.25)"}
    corr_script = w2.selectbox("Game Script (B29)", options=list(script_map.keys()), format_func=lambda x: script_map[x])

    pace_adj = st.slider("Combined Pace Delta (sec/play)", -3.0, 3.0, 0.0, 0.5)

    inj_map = {0.0: "Healthy / Priced In (0.0)", -1.5: "Priced-In QB Out (-1.5)", -3.0: "Key Cluster (-3.0)", -4.5: "Late Unpriced QB Out (-4.5)", 1.5: "Starter Returning (+1.5)"}
    i1, i2 = st.columns(2)
    away_inj = i1.selectbox(f"{away_team} Injury (B44)", options=list(inj_map.keys()), format_func=lambda x: inj_map[x])
    home_inj = i2.selectbox(f"{home_team} Injury (B45)", options=list(inj_map.keys()), format_func=lambda x: inj_map[x])
    backup_qb_var = st.checkbox("Backup QB Variance Boost (+1.5 Std Dev, B46)", value=False)

if st.button("🚀 Run 10,000 Simulations", type="primary", use_container_width=True):
    n_sims = 10000
    rng = np.random.default_rng()
    away_mean = max(3.0, (vegas_weight * away_vegas_pts) + ((1.0 - vegas_weight) * away_pwr) + (-pace_adj * 0.225) + (wind_mph / 2.0) + away_inj)
    home_mean = max(3.0, (vegas_weight * home_vegas_pts) + ((1.0 - vegas_weight) * home_pwr) + (-pace_adj * 0.225) + (wind_mph / 2.0) + home_inj)
    sd_boost = 1.5 if backup_qb_var else 0.0
    z1, z2 = rng.standard_normal(n_sims), rng.standard_normal(n_sims)
    z_away = corr_script * z1 + np.sqrt(max(0.0, 1.0 - corr_script**2)) * z2
    sim_away = map_to_nfl_score(np.maximum(0.0, away_mean + z_away * (away_sd + sd_boost)))
    sim_home = map_to_nfl_score(np.maximum(0.0, home_mean + z1 * (home_sd + sd_boost)))

    away_win, home_win, tie_pct = np.mean(sim_away > sim_home) * 100, np.mean(sim_home > sim_away) * 100, np.mean(sim_away == sim_home) * 100
    home_margin = sim_home - sim_away
    h_cov, a_cov = np.sum((home_margin + home_spread) > 0), np.sum((home_margin + home_spread) < 0)
    home_cover, away_cover = (h_cov / max(1, h_cov + a_cov)) * 100, (a_cov / max(1, h_cov + a_cov)) * 100

    sim_totals = sim_away + sim_home
    ov_raw, un_raw = np.sum(sim_totals > ou_total), np.sum(sim_totals < ou_total)
    over_pct, under_pct = (ov_raw / max(1, ov_raw + un_raw)) * 100, (un_raw / max(1, ov_raw + un_raw)) * 100

    proj_away, proj_home = float(np.mean(sim_away)), float(np.mean(sim_home))
    proj_spread, proj_total = proj_away - proj_home, proj_away + proj_home

    bets = {f"{away_team} {away_spread:+.1f}": away_cover, f"{home_team} {home_spread:+.1f}": home_cover, f"Over {ou_total}": over_pct, f"Under {ou_total}": under_pct}
    best_bet = max(bets, key=bets.get)
    best_prob = bets[best_bet]
    tier = "Tier 1 (56.0%+ Strong)" if best_prob >= 56.0 else ("Tier 2 (53.5-55.9% Lean)" if best_prob >= 53.5 else "Tier 3 (<53.5% Pass)")

    st.session_state.sim_results = {
        "away_team": away_team, "home_team": home_team, "away_spread": away_spread, "home_spread": home_spread, "ou_total": ou_total,
        "proj_away": proj_away, "proj_home": proj_home, "proj_spread": proj_spread, "proj_total": proj_total,
        "away_win": away_win, "home_win": home_win, "tie_pct": tie_pct, "away_cover": away_cover, "home_cover": home_cover,
        "over_pct": over_pct, "under_pct": under_pct, "best_bet": best_bet, "best_prob": best_prob, "tier": tier
    }

if st.session_state.sim_results:
    r = st.session_state.sim_results
    st.markdown("---")
    st.subheader("📊 Simulation Output (10,000 Trials)")
    m1, m2, m3 = st.columns(3)
    m1.metric("Proj Score", f"{r['proj_away']:.1f} - {r['proj_home']:.1f}")
    m2.metric("Model Spread", f"{r['proj_spread']:+.1f}", delta=f"{r['proj_spread'] - r['home_spread']:+.1f} vs Vegas", delta_color="off")
    m3.metric("Model Total", f"{r['proj_total']:.1f}", delta=f"{r['proj_total'] - r['ou_total']:+.1f} vs O/U", delta_color="off")

    st.markdown(f"**Straight-Up Win %:** {r['away_team']} **{r['away_win']:.1f}%** | {r['home_team']} **{r['home_win']:.1f}%** *(Tie: {r['tie_pct']:.1f}%)*")
    b1, b2 = st.columns(2)
    b1.info(f"**Spread Cover %**\n\n• {r['away_team']} ({r['away_spread']:+.1f}): **{r['away_cover']:.1f}%**\n\n• {r['home_team']} ({r['home_spread']:+.1f}): **{r['home_cover']:.1f}%**")
    b2.info(f"**Game Total %**\n\n• Over {r['ou_total']}: **{r['over_pct']:.1f}%**\n\n• Under {r['ou_total']}: **{r['under_pct']:.1f}%**")

    st.markdown(f"### 🎯 Top Signal: **{r['best_bet']}** — **{r['best_prob']:.1f}%** (`{r['tier']}`)")
    st.progress(min(1.0, max(0.0, r['best_prob'] / 100.0)))
    st.caption("Break-even (-110 odds): **52.4%** | Tier 2: **53.5%** | Tier 1: **56.0%**")

    if st.button("📝 Log Game to GameLog", use_container_width=True):
        new_row = pd.DataFrame([{
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M"), "Matchup": f"{r['away_team']} @ {r['home_team']}",
            "Vegas Spread": r["home_spread"], "Sim Spread": round(r["proj_spread"], 1), "Spread Edge": round(r["proj_spread"] - r["home_spread"], 1),
            "Vegas Total": r["ou_total"], "Sim Total": round(r["proj_total"], 1), "Total Edge": round(r["proj_total"] - r["ou_total"], 1),
            "Away Win %": round(r["away_win"], 1), "Home Win %": round(r["home_win"], 1),
            "Away Cover %": round(r["away_cover"], 1), "Home Cover %": round(r["home_cover"], 1),
            "Over %": round(r["over_pct"], 1), "Under %": round(r["under_pct"], 1),
            "Best Play": r["best_bet"], "Confidence Tier": r["tier"], "Hit Prob %": round(r["best_prob"], 1)
        }])
        st.session_state.gamelog = pd.concat([st.session_state.gamelog, new_row], ignore_index=True)
        st.success(f"Logged {r['away_team']} @ {r['home_team']}!")

st.markdown("---")
st.subheader("📒 GameLog")
if len(st.session_state.gamelog) > 0:
    st.dataframe(st.session_state.gamelog, use_container_width=True)
    st.download_button("⬇️ Download GameLog CSV", st.session_state.gamelog.to_csv(index=False).encode("utf-8"), f"nfl_gamelog_{datetime.now().strftime('%Y%m%d')}.csv", "text/csv", use_container_width=True)
else:
    st.caption("No games logged yet. Run a simulation and tap **Log Game to GameLog**.")
