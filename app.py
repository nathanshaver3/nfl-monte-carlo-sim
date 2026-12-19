# Degen Sim Lab — app v68
# v68: NFL injury suggestion fix — 2+ defenders out now still suggests 'Def Starters Out — Priced In (+0.5 Opp)' when the only offensive players out are rotation-level (previously one rotation lineman out sent the card to Healthy and silently dropped the defenders).
# v67: NFL injury report dates now use first-seen tracking like the NBA (ESPN re-dates an entry when game-day inactives post, which made old absences look like breaking news and wrongly triggered the lighter 25% stress haircut). A re-listed absence keeps the earliest date this server saw; a date 6+ days later counts as a new episode. The AI facts say when a date was reset.
# v66: (1) Tier 2b Lean: a stress-tested 52.9–53.5% play is labeled a small Lean (still Tier 3 internally, so cards/logs/colors are unchanged); the tweet says Lean and the GameLog calibration box tracks Leans separately. (2) An Out player whose ESPN report is 30+ days old (720h) is treated as long-term already in the stats (NBA and NFL) — fixes e.g. a player out since August being counted as a fresh starter absence.
# v65: NFL now matches the NBA logic from v64: (1) non-QB absences 48h+ old count half toward the power-blend guard (NFL injury reports carry a date, now shown as 'reported Xh ago' in the AI facts too); a QB1 absence always counts in full. (2) The stress test cuts injury presets by only 25% (not 50%) when a starter's absence is under 3h old; weather and regression are still halved.
# v64: (1) Trade-pending / not-injury-related players are no longer treated as injured starters: no injury preset, no lost impact, tagged in the report, and a roster change by trade zeroes the power blend with its own note. (2) NBA lost impact for absences 72h+ old counts half (the line and Last-3 stats already reflect them). (3) NBA stress test cuts injury presets by only 25% (not 50%) when a starter/star's absence is under 3h old; the rest card is still halved. (4) Stress test is skipped (copied from full model) when no hand-set adjustment is active, which removes overtime noise. (5) GameLog saves full-model tier/% columns and the calibration box shows how the plays the stress test cut actually did.
# v63: Stress-tested numbers everywhere you share a pick: the ATS cover and Total boxes now show the stress-tested % (each side's lower number), the copy-report lists full model -> stress-tested for the spread and total plus what was halved, the power weight and the gap breakdown, and the tweet says 'stress-tested'. Moneyline / projected score / model line stay full-model and are labeled that way.
# v62: The top bet card, edge, progress bar, tweet and GameLog now show the STRESS-TESTED win probability (the lower of the full model and the 'hand-set adjustments halved' run), and the best play is the side with the best stress-tested probability. The full-model number is still shown in the cover / total boxes and the stress-test line.
# v61: NFL fixes from the SF @ LAC run: (1) a backup / third-string QB who is out (no snap history) is no longer treated as QB1 Out, so the real injuries (starters out) get suggested again; (2) the Tier 3 downgrade text now names the adjustments that were actually halved; (3) the red-zone / turnover regression terms are halved and capped at +/-1.5 pts per team (NFL_REG_WEIGHT / NFL_REG_CAP) because they were creating most of the edge on their own.
# v60: NBA injury presets get the same treatment as NFL (v59): the full effect on the point margin is kept, but only NBA_INJ_TOTAL_PASS (0.5) of the effect on the combined total, so a single preset can't create an Under / Over lean by itself.
# v59: NFL injury presets no longer swing the TOTAL as hard as the margin. Each preset's effect on the combined score is scaled by NFL_INJ_TOTAL_PASS (0.5) while the margin effect is kept exactly, so a single -3.0 preset can't by itself create an Under lean. Change the constant to 1.0 for the old behavior or 0.0 for margin-only.
# v58: TRUE TIERS. A Tier 1 / Tier 2 label now has to survive a stress test: the sim is re-run with the hand-set adjustments (rest, injury, weather/regression) cut in half, and the tier uses the LOWER of the two win probabilities. A game that has already started is never a play. The NBA rest card now shifts the MARGIN only (it no longer secretly pushes every back-to-back toward the Under). GameLog tiers follow the same rule.
# v57: POWER-BLEND GUARD (NFL + NBA): the 15% season-ratings blend is scaled down by how much a team has lost to injuries (NBA: out minutes; NFL: QB / starters), using the lower weight of the two teams, so stale ratings can't create a fake Tier 1. Also: edge breakdown (power vs rest/injury) + Tier 1 warning, time-to-tip warning, Power Wt / closing-line / CLV columns in the GameLog, calibration view, GameLog auto-save to the server temp folder, injury first-seen times kept across sessions, BREAKING hidden on depth players, AI deduction guard for every injury preset with a point value (NFL too), AI told about the power weight.
# v56: NBA rotation players who are out now get a proper suggestion (small -0.5 only if the report is under 3 hours old, otherwise neutral) instead of being called "low-minute depth"; standard back-to-backs are suggested as Neutral (the -1.5 is suggested only when it is also a 3rd game in 4 nights; manual matchups never suggest a rest deduction); a re-listed injury keeps its ORIGINAL report time so it is not re-tagged BREAKING; AI Review gets a back-to-back rule and the deduction guard now covers 'Rotation Player Out'; ESPN 404 on a player with no stats is treated as 0 games instead of an error.
# v55: NBA injury cards use report AGE (late-scratch presets only for reports under 3 hours old; a fresh report is never auto-labeled long-term); AI judges the CURRENT setting and follows the priced-in rule; line-move tracker with a "Use current ESPN line" button.
# v54: "📋 Copy full report" box (one tap copies the whole page as plain text) for NFL and NBA. Nothing else changed.
# v53: AI Review tries up to 3 Gemini models (25s each, fast Flash-Lite first, only models your key can call) and has a Troubleshoot button.
# v52: AI Review no longer hangs — default model gemini-3.6-flash (3.8-flash has widely reported slowdowns), low thinking effort, 40-second timeout with a clear message.
# v51: AI Review works on the FREE Gemini tier (Google Search optional via GEMINI_SEARCH), feeds ESPN injury notes + team headlines.
# v51: AI Review works on the FREE Gemini tier (Google Search is now optional via GEMINI_SEARCH), feeds the AI ESPN injury notes + team headlines, and gives accurate quota-error messages.
# v50: "AI Review All Cards" (Gemini + Google Search) for NFL and NBA, plus an AI Verdict column in the GameLog. Needs GEMINI_API_KEY in Streamlit Secrets.
# v50: "AI Review All Cards" (Gemini + Google Search) for NFL and NBA, plus an AI Verdict column in the GameLog. Needs GEMINI_API_KEY in Streamlit Secrets.
# v49: NBA minutes now come from ESPN's one-call season leaderboard matched by name + team (the injury feed has no usable player id); robust id fallback; clearer failure reasons.
# v48: NBA fixes — per-player minutes lookup (no global kill-switch, tolerant parser, visible failure reason), SD scales with sqrt(total), script options carry their own variance setting.
# v48: NBA fixes — per-player minutes lookup (no global kill-switch, tolerant parser, visible failure reason), SD scales with sqrt(total), script options carry their own variance setting.
# v47: NBA mode (tap the NBA switch under the banner). NFL path unchanged from v46.
# v46: failed injury/weather feeds are no longer cached (60s retry memory + visible warning); script wording and manual-line note fixed.
# v45: optional "Use recommendation" buttons restored (no Apply All); neutral-rule banner shortened.
# v44: ESPN week/odds/final-score feed, Quick-Load slate game, auto line + override reset on team change,
#      neutral-first defaults (Apply All removed), week badge, copy-able X post,
#      iPhone-safe CSV drawer, one-tap auto-grade, tightened wind / injury rules. Engine unchanged from v43.
import streamlit as st
import numpy as np
import re
import pandas as pd
import requests
import json as _json
from io import StringIO, BytesIO
from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo
import time as _time
import streamlit.components.v1 as components
import os
import tempfile

st.set_page_config(page_title="Degen Sim Lab", page_icon="🏈", layout="centered")

st.markdown("""
<style>
/* Mobile-first compact spacing so banner & controls stay visible above the fold */
header[data-testid="stHeader"] { height: 2.2rem; }
.block-container {
    padding-top: 2.35rem !important;
    padding-bottom: 2.0rem !important;
    padding-left: 0.75rem !important;
    padding-right: 0.75rem !important;
    max-width: 640px;
}
div[data-testid="stMetricValue"] { font-size: 1.25rem; font-weight: 700; }

/* Compact Mobile-Friendly Header Banner (Theme-Safe High Contrast) */
.lab-banner {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%) !important;
    border: 1px solid #334155 !important;
    border-left: 5px solid #22c55e !important;
    border-radius: 10px;
    padding: 9px 13px;
    margin-bottom: 8px;
    color: #ffffff !important;
    text-align: center;
}
.lab-title {
    font-size: 1.32rem;
    font-weight: 800;
    color: #ffffff !important;
    letter-spacing: -0.02em;
    line-height: 1.2;
    margin: 0;
}
.lab-sub {
    font-size: 0.74rem;
    color: #cbd5e1 !important;
    margin-top: 2px;
    line-height: 1.3;
}

/* Pinned Info Strip (Theme-Safe High Contrast) */
.pinned-strip {
    background-color: #161b22 !important;
    border: 1px solid #30363d !important;
    border-left: 3px solid #3b82f6 !important;
    border-radius: 8px;
    padding: 8px 11px;
    font-size: 0.76rem;
    line-height: 1.45;
    color: #e2e8f0 !important;
    margin-top: 4px;
    margin-bottom: 10px;
}
.pinned-strip b {
    color: #ffffff !important;
}
.pinned-code {
    background-color: #0f172a !important;
    color: #7dd3fc !important;
    padding: 1px 5px;
    border-radius: 4px;
    font-family: monospace;
    font-size: 0.73rem;
}

/* Live Recommendation Cards — Self-Contained High-Contrast Surface */
.live-card {
    background-color: #161b22 !important;
    border: 1px solid #30363d !important;
    border-radius: 8px;
    padding: 9px 11px;
    font-size: 0.78rem;
    line-height: 1.44;
    margin-top: 4px;
    margin-bottom: 9px;
    color: #e6edf3 !important;
}
.live-card-hdr {
    font-weight: 700;
    color: #ffffff !important;
    margin-bottom: 2px;
    font-size: 0.82rem;
}
.live-body {
    color: #e6edf3 !important;
}
.live-pick {
    color: #4ade80 !important;
    font-weight: 700;
}
.badge-out { color: #ff7b72 !important; font-weight: 700; }
.badge-q { color: #facc15 !important; font-weight: 700; }

/* Eye-Catching Tier Bet Callout Cards (Explicit High Contrast in Both Light & Dark Themes) */
.tier-card-t1 {
    background: linear-gradient(135deg, #064e3b 0%, #065f46 100%) !important;
    border: 2px solid #10b981 !important;
    box-shadow: 0 4px 16px rgba(16, 185, 129, 0.28);
    border-radius: 12px;
    padding: 13px 15px;
    margin: 10px 0 8px 0;
    color: #ffffff !important;
}
.tier-card-t2 {
    background: linear-gradient(135deg, #78350f 0%, #92400e 100%) !important;
    border: 2px solid #f59e0b !important;
    box-shadow: 0 4px 16px rgba(245, 158, 11, 0.26);
    border-radius: 12px;
    padding: 13px 15px;
    margin: 10px 0 8px 0;
    color: #ffffff !important;
}
.tier-card-t3 {
    background: linear-gradient(135deg, #1e293b 0%, #334155 100%) !important;
    border: 1.5px solid #64748b !important;
    border-radius: 12px;
    padding: 13px 15px;
    margin: 10px 0 8px 0;
    color: #ffffff !important;
}
.tier-pill-t1 {
    display: inline-block;
    background-color: #10b981 !important;
    color: #052e16 !important;
    font-weight: 800;
    font-size: 0.70rem;
    padding: 2px 9px;
    border-radius: 999px;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}
.tier-pill-t2 {
    display: inline-block;
    background-color: #fbbf24 !important;
    color: #451a03 !important;
    font-weight: 800;
    font-size: 0.70rem;
    padding: 2px 9px;
    border-radius: 999px;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}
.tier-pill-t3 {
    display: inline-block;
    background-color: #cbd5e1 !important;
    color: #0f172a !important;
    font-weight: 800;
    font-size: 0.70rem;
    padding: 2px 9px;
    border-radius: 999px;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}
.tier-main-pick {
    font-size: 1.24rem;
    font-weight: 800;
    color: #ffffff !important;
    margin-top: 5px;
    margin-bottom: 4px;
}
.tier-stats-row {
    font-size: 0.82rem;
    color: #f1f5f9 !important;
    font-weight: 600;
}
.tier-why-txt {
    font-size: 0.78rem;
    color: #e2e8f0 !important;
    margin-top: 5px;
}
</style>
""", unsafe_allow_html=True)

# All dropdowns are select-only (no typing / no on-screen keyboard); only Spread and Total accept typed numbers
TEAM_LOCK_CSS = """
<style>
div[data-baseweb="select"] input {
    caret-color: transparent !important;
    cursor: pointer !important;
    user-select: none !important;
}
div[data-baseweb="select"] input::selection { background: transparent; }
div[data-baseweb="select"] { cursor: pointer; }
</style>
"""
st.markdown(TEAM_LOCK_CSS, unsafe_allow_html=True)

st.markdown("""
<style>
.neutral-banner {
    background-color: #0b2a3a !important;
    border: 1px solid #1e5a78 !important;
    border-left: 4px solid #38bdf8 !important;
    border-radius: 8px;
    padding: 8px 11px;
    font-size: 0.76rem;
    line-height: 1.45;
    color: #e0f2fe !important;
    margin: 6px 0 8px 0;
}
.neutral-banner b { color: #ffffff !important; }
.week-badge { color: #7dd3fc !important; font-weight: 700; }
</style>
""", unsafe_allow_html=True)

LOCK_JS = """
<script>
(function() {
  const doc = window.parent.document;
  function lock() {
    doc.querySelectorAll('div[data-baseweb="select"] input').forEach(function(el) {
      el.setAttribute('readonly', 'true');
      el.setAttribute('inputmode', 'none');
      el.setAttribute('autocomplete', 'off');
    });
  }
  lock();
  if (!window.parent.__selectLockObs) {
    window.parent.__selectLockObs = new MutationObserver(lock);
    window.parent.__selectLockObs.observe(doc.body, {childList: true, subtree: true});
  }
})();
</script>
"""

def select_only(target, label, options, **kwargs):
    """Select-only dropdown: filter_mode=None disables typing natively (newer Streamlit); older versions fall back to the CSS/JS lock."""
    try:
        return target.selectbox(label, options, filter_mode=None, **kwargs)
    except TypeError:
        return target.selectbox(label, options, **kwargs)

RETRACTABLE_ROOFS = ["Arizona", "Atlanta", "Dallas", "Houston", "Indianapolis"]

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

ESPN_TO_TEAM = {v: k for k, v in TEAM_TO_ESPN.items()}

# (Venue, IsDome, Lat, Lon, Stadium IANA Timezone)
TEAM_COORDS = {
    "Arizona": ("State Farm Stadium · Glendale, AZ (Dome)", True, 33.5276, -112.2626, "America/Phoenix"),
    "Atlanta": ("Mercedes-Benz Stadium · Atlanta, GA (Dome)", True, 33.7554, -84.4006, "America/New_York"),
    "Baltimore": ("M&T Bank Stadium · Baltimore, MD", False, 39.2780, -76.6227, "America/New_York"),
    "Buffalo": ("Highmark Stadium · Orchard Park, NY", False, 42.7738, -78.7870, "America/New_York"),
    "Carolina": ("Bank of America Stadium · Charlotte, NC", False, 35.2258, -80.8528, "America/New_York"),
    "Chicago": ("Soldier Field · Chicago, IL", False, 41.8623, -87.6167, "America/Chicago"),
    "Cincinnati": ("Paycor Stadium · Cincinnati, OH", False, 39.0955, -84.5161, "America/New_York"),
    "Cleveland": ("Huntington Bank Field · Cleveland, OH", False, 41.5061, -81.6995, "America/New_York"),
    "Dallas": ("AT&T Stadium · Arlington, TX (Dome)", True, 32.7473, -97.0945, "America/Chicago"),
    "Denver": ("Empower Field · Denver, CO", False, 39.7439, -105.0201, "America/Denver"),
    "Detroit": ("Ford Field · Detroit, MI (Dome)", True, 42.3400, -83.0456, "America/Detroit"),
    "Green Bay": ("Lambeau Field · Green Bay, WI", False, 44.5013, -88.0622, "America/Chicago"),
    "Houston": ("NRG Stadium · Houston, TX (Dome)", True, 29.6847, -95.4107, "America/Chicago"),
    "Indianapolis": ("Lucas Oil Stadium · Indianapolis, IN (Dome)", True, 39.7601, -86.1639, "America/Indiana/Indianapolis"),
    "Jacksonville": ("EverBank Stadium · Jacksonville, FL", False, 30.3239, -81.6373, "America/New_York"),
    "Kansas City": ("Arrowhead Stadium · Kansas City, MO", False, 39.0489, -94.4839, "America/Chicago"),
    "Las Vegas": ("Allegiant Stadium · Las Vegas, NV (Dome)", True, 36.0909, -115.1833, "America/Los_Angeles"),
    "LA Chargers": ("SoFi Stadium · Inglewood, CA (Dome)", True, 33.9535, -118.3390, "America/Los_Angeles"),
    "LA Rams": ("SoFi Stadium · Inglewood, CA (Dome)", True, 33.9535, -118.3390, "America/Los_Angeles"),
    "Miami": ("Hard Rock Stadium · Miami Gardens, FL", False, 25.9580, -80.2389, "America/New_York"),
    "Minnesota": ("U.S. Bank Stadium · Minneapolis, MN (Dome)", True, 44.9736, -93.2575, "America/Chicago"),
    "New England": ("Gillette Stadium · Foxborough, MA", False, 42.0909, -71.2643, "America/New_York"),
    "New Orleans": ("Caesars Superdome · New Orleans, LA (Dome)", True, 29.9511, -90.0812, "America/Chicago"),
    "NY Giants": ("MetLife Stadium · East Rutherford, NJ", False, 40.8128, -74.0742, "America/New_York"),
    "NY Jets": ("MetLife Stadium · East Rutherford, NJ", False, 40.8128, -74.0742, "America/New_York"),
    "Philadelphia": ("Lincoln Financial Field · Philadelphia, PA", False, 39.9008, -75.1675, "America/New_York"),
    "Pittsburgh": ("Acrisure Stadium · Pittsburgh, PA", False, 40.4468, -80.0158, "America/New_York"),
    "San Francisco": ("Levi's Stadium · Santa Clara, CA", False, 37.4033, -121.9694, "America/Los_Angeles"),
    "Seattle": ("Lumen Field · Seattle, WA", False, 47.5952, -122.3316, "America/Los_Angeles"),
    "Tampa Bay": ("Raymond James Stadium · Tampa Bay, FL", False, 27.9759, -82.5033, "America/New_York"),
    "Tennessee": ("Nissan Stadium · Nashville, TN", False, 36.1665, -86.7713, "America/Chicago"),
    "Washington": ("Northwest Stadium · Landover, MD", False, 38.9076, -76.8645, "America/New_York")
}

TZ_SHORT = {
    "America/Los_Angeles": "PT",
    "America/Denver": "MT",
    "America/Phoenix": "MST",
    "America/Chicago": "CT",
    "America/New_York": "ET",
    "America/Detroit": "ET",
    "America/Indiana/Indianapolis": "ET"
}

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

def run_game_sim(am, hm, a_sd_, h_sd_, corr_, z1, z2, rng, n_sims):
    """One regulation + overtime sim from shared random draws. Used for the model run and for the market-only baseline."""
    z_away = corr_ * z1 + np.sqrt(max(0.0, 1.0 - corr_**2)) * z2
    sa_reg = map_score_calibrated(am, a_sd_, z_away)
    sh_reg = map_score_calibrated(hm, h_sd_, z1)
    sa, sh = sa_reg.copy(), sh_reg.copy()
    ties = (sa_reg == sh_reg)
    if np.any(ties):
        ot_home_prob = 0.5 + np.clip((hm - am) * 0.015, -0.15, 0.15)
        ot_home_wins = rng.random(n_sims) < ot_home_prob
        ot_pts = np.where(rng.random(n_sims) < 0.65, 3, 6)
        sh = np.where(ties & ot_home_wins, sh + ot_pts, sh)
        sa = np.where(ties & (~ot_home_wins), sa + ot_pts, sa)
    return sa, sh

def cover_over_pcts(sa, sh, h_sprd, ou_tot):
    """Returns (away cover %, over %) ignoring pushes."""
    mg, tot = sh - sa, sa + sh
    hc, ac = np.sum((mg + h_sprd) > 0), np.sum((mg + h_sprd) < 0)
    ov, un = np.sum(tot > ou_tot), np.sum(tot < ou_tot)
    return ac / max(1, hc + ac) * 100.0, ov / max(1, ov + un) * 100.0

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
    ("Long-Term Out — Already in Stats (0.0)", 0.0, 0.0, 1.00),
    ("Skill Depth Player Out (-0.5 Off)", -0.5, 0.0, 1.00),
    ("OL Starter Out (-0.5 Off)", -0.5, 0.0, 1.00),
    ("Multiple OL Out (-1.5 Off)", -1.5, 0.0, 1.03),
    ("Multiple Starters Out (-3.0 Off)", -3.0, 0.0, 1.05),
    ("Def Starters Out — Priced In (+0.5 Opp)", 0.0, 0.5, 1.03),
    ("CB1 / Edge / LB Out — Late (+1.5 Opp)", 0.0, 1.5, 1.00),
    ("Multiple Defenders Out — Late (+2.0 Opp)", 0.0, 2.0, 1.00)
]

INJ_LABELS = [x[0] for x in INJURY_OPTIONS]
INJ_OWN = {x[0]: x[1] for x in INJURY_OPTIONS}
INJ_OPP = {x[0]: x[2] for x in INJURY_OPTIONS}
INJ_SDM = {x[0]: x[3] for x in INJURY_OPTIONS}

TR_URLS = {
    "off": "https://www.teamrankings.com/nfl/stat/points-per-game",
    "def": "https://www.teamrankings.com/nfl/stat/opponent-points-per-game",
    "pace": "https://www.teamrankings.com/nfl/stat/seconds-per-play",
    "rz": "https://www.teamrankings.com/nfl/stat/red-zone-scoring-pct",
    "to": "https://www.teamrankings.com/nfl/stat/turnover-margin-per-game"
}

def _fetch_tr_table(url):
    for _attempt in range(2):
        try:
            html = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=8).text
            df = pd.read_html(StringIO(html))[0]
            df.columns = [str(c).strip() for c in df.columns]
            sc = [c for c in df.columns if c.isdigit() and len(c) == 4][0]
            c = pd.DataFrame({"Team": df["Team"].astype(str).str.strip()})
            for src_col, dst in [(sc, "S"), ("Last 3", "L3"), ("Home", "H"), ("Away", "A")]:
                c[dst] = pd.to_numeric(df[src_col].astype(str).str.replace("%", "", regex=False), errors="coerce")
            return c.set_index("Team")
        except Exception:
            continue
    return None

@st.cache_data(ttl=21600, show_spinner=False)
def _load_tr_cached():
    out = {}
    for k, u in TR_URLS.items():
        out[k] = _fetch_tr_table(u)
        if k in ("off", "def", "pace") and out[k] is None:
            raise RuntimeError(f"TeamRankings {k} table unavailable")
    return out

def load_tr():
    """Failed loads are never cached; falls back to last good data and records status for the warning banner."""
    if _time.time() - st.session_state.get("tr_fail_ts", 0.0) < 60.0:
        last = st.session_state.get("tr_last_good")
        st.session_state["tr_status"] = "stale" if last else "missing"
        return last or {k: None for k in TR_URLS}
    try:
        data = _load_tr_cached()
        st.session_state["tr_last_good"] = data
        st.session_state["tr_status"] = "live"
        return data
    except Exception:
        st.session_state["tr_fail_ts"] = _time.time()
        last = st.session_state.get("tr_last_good")
        st.session_state["tr_status"] = "stale" if last else "missing"
        return last or {k: None for k in TR_URLS}

LEAGUE_PATH = {"nfl": "football/nfl", "nba": "basketball/nba"}
PLAYOFF_NAMES = {1: "Wild Card", 2: "Divisional", 3: "Conference Championship", 5: "Super Bowl"}

@st.cache_data(ttl=600, show_spinner=False)
def _fetch_scoreboard(dates="", sport="nfl"):
    """Raw ESPN scoreboard JSON (free, no key). Raises on failure so a failed call is never cached."""
    params = {"dates": dates} if dates else None
    url = f"https://site.api.espn.com/apis/site/v2/sports/{LEAGUE_PATH[sport]}/scoreboard"
    resp = requests.get(url, params=params, headers={"User-Agent": "Mozilla/5.0"}, timeout=8)
    resp.raise_for_status()
    return resp.json()

def _get_scoreboard(dates="", sport="nfl"):
    """Fail-soft wrapper with a 60-second failure memory so a dead feed never slows every rerun."""
    fail_key = f"_sb_fail_{sport}"
    if _time.time() - st.session_state.get(fail_key, 0.0) < 60.0:
        return {}
    try:
        return _fetch_scoreboard(dates, sport)
    except Exception:
        st.session_state[fail_key] = _time.time()
        return {}

def _week_label(week_n, season_t):
    try:
        n = int(week_n)
    except (TypeError, ValueError):
        return ""
    try:
        t = int(season_t)
    except (TypeError, ValueError):
        t = 2
    if t == 3:
        return PLAYOFF_NAMES.get(n, f"Playoffs Wk {n}")
    if t == 1:
        return f"Preseason Week {n}"
    return f"Week {n}"

def _parse_odds(comp, home_short, away_short, home_ab, away_ab, abbr_map=None):
    """Returns (home_spread, total) from ESPN odds; either may be None if not posted."""
    odds = comp.get("odds") or []
    if not odds:
        return None, None
    o = odds[0] or {}
    total = o.get("overUnder")
    try:
        total = float(total) if total not in (None, "") else None
    except (TypeError, ValueError):
        total = None
    if total is not None and total <= 0:
        total = None
    home_spread = None
    details = str(o.get("details") or "").strip()
    if details.upper() in ("EVEN", "PK", "PICK", "PICK'EM", "PICKEM"):
        home_spread = 0.0
    else:
        m = re.match(r"^([A-Za-z]{2,4})\s+([+-]?\d+(?:\.\d+)?)$", details)
        if m:
            ab, val = m.group(1).upper(), float(m.group(2))
            abbr_map = abbr_map if abbr_map is not None else TEAM_ABBRS
            home_names = {home_ab.upper()} | {x.upper() for x in abbr_map.get(home_short, [])}
            away_names = {away_ab.upper()} | {x.upper() for x in abbr_map.get(away_short, [])}
            if ab in home_names:
                home_spread = val
            elif ab in away_names:
                home_spread = -val
    if home_spread is None:
        try:
            spv = abs(float(o.get("spread")))
        except (TypeError, ValueError):
            spv = None
        if spv is not None:
            if (o.get("homeTeamOdds") or {}).get("favorite"):
                home_spread = -spv
            elif (o.get("awayTeamOdds") or {}).get("favorite"):
                home_spread = spv
            elif spv == 0:
                home_spread = 0.0
    return home_spread, total

def _record_games(c):
    """Games played from an ESPN competitor record summary like '14-9' (or '10-3-1'); None if absent."""
    try:
        recs = c.get("records") or []
        nums = [int(x) for x in re.findall(r"\d+", str(recs[0].get("summary", "")))]
        return sum(nums) if nums else None
    except Exception:
        return None

def _parse_scoreboard(j, sport="nfl"):
    """One pass over the ESPN scoreboard JSON -> (kickoff schedule dict, live slate dict)."""
    name_map = ESPN_TO_TEAM if sport == "nfl" else NBA_ESPN_TO_TEAM
    abbr_map = TEAM_ABBRS if sport == "nfl" else NBA_ABBRS
    sched, games = {}, []
    if not isinstance(j, dict):
        j = {}
    week_n = (j.get("week") or {}).get("number")
    season_t = (j.get("season") or {}).get("type")
    for ev in j.get("events", []) or []:
        if week_n is None:
            week_n = (ev.get("week") or {}).get("number")
        if season_t is None:
            season_t = (ev.get("season") or {}).get("type")
        comp = (ev.get("competitions") or [{}])[0]
        dt_utc_str = ev.get("date")
        home_short = away_short = None
        home_ab = away_ab = ""
        home_score = away_score = None
        home_gp = away_gp = None
        home_id = away_id = ""
        for c in comp.get("competitors", []) or []:
            tm = c.get("team") or {}
            short = name_map.get(tm.get("displayName", ""))
            try:
                sc = int(float(c.get("score"))) if c.get("score") not in (None, "") else None
            except (TypeError, ValueError):
                sc = None
            if c.get("homeAway") == "home":
                home_short, home_ab, home_score, home_gp = short, str(tm.get("abbreviation", "")), sc, _record_games(c)
                home_id = str(tm.get("id", ""))
            elif c.get("homeAway") == "away":
                away_short, away_ab, away_score, away_gp = short, str(tm.get("abbreviation", "")), sc, _record_games(c)
                away_id = str(tm.get("id", ""))
        if not (home_short and away_short and dt_utc_str):
            continue
        try:
            dt_utc = datetime.fromisoformat(dt_utc_str.replace("Z", "+00:00"))
        except ValueError:
            continue
        sched[(away_short, home_short)] = dt_utc
        sched[("HOME_ANY", home_short)] = dt_utc
        stype = ((comp.get("status") or ev.get("status") or {}).get("type")) or {}
        h_sprd, tot = _parse_odds(comp, home_short, away_short, home_ab, away_ab, abbr_map)
        games.append({
            "away": away_short, "home": home_short, "dt": dt_utc,
            "home_spread": h_sprd, "total": tot,
            "completed": bool(stype.get("completed")), "state": str(stype.get("state", "")),
            "away_score": away_score, "home_score": home_score,
            "away_gp": away_gp, "home_gp": home_gp, "away_id": away_id, "home_id": home_id,
        })
    games.sort(key=lambda g: g["dt"])
    return sched, {"label": _week_label(week_n, season_t) if sport == "nfl" else "", "games": games}

def load_espn_schedule():
    """Kickoff date/time lookup (same ESPN call as the slate)."""
    return _parse_scoreboard(_get_scoreboard(""))[0]

def load_espn_slate():
    """Live NFL week label, per-game lines (home spread / total) and final scores."""
    return _parse_scoreboard(_get_scoreboard(""))[1]

def load_final_scores(dates, sport="nfl"):
    """Final scores for completed games on the given dates (and the next day, for late kickoffs)."""
    finals, reached, seen = {}, False, set()
    for d in dates:
        for dd in (d, d + timedelta(days=1)):
            key = dd.strftime("%Y%m%d")
            if key in seen:
                continue
            seen.add(key)
            j = _get_scoreboard(key, sport)
            if not j:
                continue
            reached = True
            for g in _parse_scoreboard(j, sport)[1]["games"]:
                if g["completed"] and g["away_score"] is not None and g["home_score"] is not None:
                    finals[(g["away"], g["home"])] = (g["away_score"], g["home_score"])
    return finals, reached

def get_auto_kickoff_stadium_dt(away_t, home_t, sched):
    """Resolves kickoff date & hour in the home stadium's local timezone automatically."""
    _, _, _, _, stadium_tz_str = TEAM_COORDS.get(home_t, (home_t, False, 39.0, -94.5, "America/New_York"))
    st_tz = ZoneInfo(stadium_tz_str)

    dt_utc = sched.get((away_t, home_t)) or sched.get(("HOME_ANY", home_t))
    if dt_utc is not None:
        dt_local = dt_utc.astimezone(st_tz)
        return dt_local.date(), time(dt_local.hour, dt_local.minute), stadium_tz_str, True

    now_st = datetime.now(st_tz)
    wd = now_st.weekday()
    if wd in (3, 0):
        target_d = now_st.date()
        default_t = time(20, 15)
    elif wd == 6:
        target_d = now_st.date()
        default_t = time(13, 0)
    else:
        days_to_sun = (6 - wd) % 7
        target_d = now_st.date() + timedelta(days=days_to_sun)
        default_t = time(13, 0)
    return target_d, default_t, stadium_tz_str, False

@st.cache_data(ttl=1800, show_spinner=False)
def _load_kickoff_weather_cached(home_t, game_date_iso, kickoff_hhmm, roof_open=False):
    """Fetches hourly forecast at the home stadium's coordinates & local timezone for the kickoff window."""
    venue, is_dome, lat, lon, stadium_tz_str = TEAM_COORDS.get(
        home_t, (home_t, False, 39.0, -94.5, "America/New_York")
    )
    if is_dome and roof_open and home_t in RETRACTABLE_ROOFS:
        is_dome = False
        venue = venue.replace(" (Dome)", "") + " (Roof Open)"
    stadium_tz = ZoneInfo(stadium_tz_str)
    y, m, d = map(int, game_date_iso.split("-"))
    hh, mm = map(int, kickoff_hhmm.split(":"))
    dt_stadium = datetime(y, m, d, hh, mm, tzinfo=stadium_tz)

    s_abbr = TZ_SHORT.get(stadium_tz_str, dt_stadium.tzname() or "Local")
    kickoff_display = f"{dt_stadium.strftime('%a %b %d · %I:%M %p')} {s_abbr}"

    if is_dome:
        return {
            "venue": venue,
            "is_dome": True,
            "kickoff_display": kickoff_display,
            "tz_abbr": s_abbr,
            "rec_val": 0.0,
            "rec_lbl": "Dome / Calm (0.0)",
            "why": ("Retractable roof assumed closed — zero wind, cold, or precipitation impact. Switch Roof Status to Open if the roof is announced open." if home_t in RETRACTABLE_ROOFS else "Indoor dome — zero wind, cold, or precipitation impact."),
            "severe_weather": False,
            "wind_impact": False,
            "wx_reason_short": ""
        }

    try:
        date_str = dt_stadium.strftime("%Y-%m-%d")
        u = (
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
            f"&hourly=temperature_2m,wind_speed_10m,wind_gusts_10m,precipitation_probability,precipitation"
            f"&temperature_unit=fahrenheit&wind_speed_unit=mph&precipitation_unit=inch&timezone={stadium_tz_str}"
            f"&start_date={date_str}&end_date={date_str}"
        )
        r = requests.get(u, timeout=8).json()
        if r.get("error"):
            raise RuntimeError("forecast service error")
        hourly = r.get("hourly", {})
        times = hourly.get("time", [])

        if not times:
            return {
                "venue": venue,
                "is_dome": False,
                "kickoff_display": kickoff_display,
                "tz_abbr": s_abbr,
                "rec_val": 0.0,
                "rec_lbl": "Dome / Calm (0.0)",
                "why": "Outside 16-day forecast window — verify closer to kickoff.",
                "severe_weather": False,
                "wind_impact": False,
                "wx_reason_short": ""
            }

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
        avg_precip = float(np.mean(precips)) if precips else 0.0

        eff_wind = max(avg_wind, avg_wind + 0.35 * max(0.0, max_gust - avg_wind))
        is_wintry_or_heavy = (max_precip >= 0.08 or max_pprob >= 65) and (avg_temp <= 34.0 or max_precip >= 0.20)
        is_steady_rain = (max_pprob >= 70) or (max_precip >= 0.05)
        moderate_rain = (avg_precip >= 0.10) or (max_precip >= 0.20)

        cond_summary = f"{avg_temp:.0f}°F · {avg_wind:.0f} mph wind (gusts {max_gust:.0f} mph) · {max_pprob}% precip"
        if max_precip > 0:
            cond_summary += f" ({avg_precip:.2f} in/hr avg, peak {max_precip:.2f})"

        if avg_wind >= 20.0 or (is_wintry_or_heavy and avg_temp <= 34.0):
            return {
                "venue": venue, "is_dome": False, "kickoff_display": kickoff_display, "tz_abbr": s_abbr,
                "rec_val": -4.5, "rec_lbl": "20+ mph / Snow (-4.5)",
                "why": f"{cond_summary} — severe wind/snow suppresses deep passing & FG range.",
                "severe_weather": True, "wind_impact": True,
                "wx_reason_short": "severe stadium wind/snow"
            }
        elif eff_wind >= 16.0 or is_wintry_or_heavy:
            return {
                "venue": venue, "is_dome": False, "kickoff_display": kickoff_display, "tz_abbr": s_abbr,
                "rec_val": -2.5, "rec_lbl": "16–20 mph (-2.5)",
                "why": f"{cond_summary} — strong wind/wet turf favors ground game.",
                "severe_weather": True, "wind_impact": True,
                "wx_reason_short": "strong stadium wind/heavy precip"
            }
        elif avg_wind >= 12.0 or max_gust >= 22.0 or is_steady_rain:
            wind_driven = avg_wind >= 12.0 or max_gust >= 22.0
            if is_steady_rain and wind_driven:
                reason_note = f"wind plus {max_pprob}% rain chance — slick ball and crosswind drag on deep throws."
                short_tag = f"{max_pprob}% rain + wind"
            elif is_steady_rain and moderate_rain:
                reason_note = f"high rain chance ({max_pprob}%) with moderate rainfall (avg {avg_precip:.2f} in/hr) — slick turf creates wet-ball passing drag."
                short_tag = f"{max_pprob}% stadium rain"
            elif is_steady_rain:
                reason_note = f"rain likely ({max_pprob}%) but light amounts (avg {avg_precip:.2f} in/hr) — small passing drag, no game-script change."
                short_tag = f"{max_pprob}% light rain"
            else:
                reason_note = "dry but gusty — mild crosswind drag on deep throws; little effect on game script."
                short_tag = "stadium wind (dry)"
            return {
                "venue": venue, "is_dome": False, "kickoff_display": kickoff_display, "tz_abbr": s_abbr,
                "rec_val": -1.0, "rec_lbl": "12–15 mph (-1.0)",
                "why": f"{cond_summary} — {reason_note}",
                "severe_weather": False,
                "wind_impact": bool(moderate_rain or eff_wind >= 15.0),
                "wet": bool(moderate_rain),
                "wx_reason_short": short_tag
            }
        else:
            cold_note = " (brisk temps, calm air)" if avg_temp <= 36.0 else ""
            if avg_wind >= 9.0 or max_gust >= 18.0:
                why_txt = f"{cond_summary} — dry/breezy, monitor pregame; no point deduction needed."
            else:
                why_txt = f"{cond_summary} — clean outdoor conditions{cold_note}."
            return {
                "venue": venue, "is_dome": False, "kickoff_display": kickoff_display, "tz_abbr": s_abbr,
                "rec_val": 0.0, "rec_lbl": "Dome / Calm (0.0)",
                "why": why_txt,
                "severe_weather": False, "wind_impact": False,
                "wx_reason_short": ""
            }
    except Exception:
        raise  # never cache a failed forecast; load_kickoff_weather() handles the fallback

def load_kickoff_weather(home_t, game_date_iso, kickoff_hhmm, roof_open=False):
    """Fail-soft wrapper: a failed forecast shows a verify-pregame note and is retried after 60 seconds."""
    venue, is_dome, lat, lon, stadium_tz_str = TEAM_COORDS.get(
        home_t, (home_t, False, 39.0, -94.5, "America/New_York")
    )
    outdoors = (not is_dome) or (roof_open and home_t in RETRACTABLE_ROOFS)
    if (not outdoors) or (_time.time() - st.session_state.get("_wx_fail", 0.0) >= 60.0):
        try:
            return _load_kickoff_weather_cached(home_t, game_date_iso, kickoff_hhmm, roof_open)
        except Exception:
            st.session_state["_wx_fail"] = _time.time()
    if is_dome and roof_open and home_t in RETRACTABLE_ROOFS:
        venue = venue.replace(" (Dome)", "") + " (Roof Open)"
    y, m, d = map(int, game_date_iso.split("-"))
    hh, mm = map(int, kickoff_hhmm.split(":"))
    dt_stadium = datetime(y, m, d, hh, mm, tzinfo=ZoneInfo(stadium_tz_str))
    s_abbr = TZ_SHORT.get(stadium_tz_str, dt_stadium.tzname() or "Local")
    return {
        "venue": venue, "is_dome": False,
        "kickoff_display": f"{dt_stadium.strftime('%a %b %d · %I:%M %p')} {s_abbr}", "tz_abbr": s_abbr,
        "rec_val": 0.0, "rec_lbl": "Dome / Calm (0.0)",
        "why": "Weather feed unavailable — verify pregame stadium wind.",
        "severe_weather": False, "wind_impact": False,
        "wx_reason_short": ""
    }

@st.cache_data(ttl=3600, show_spinner=False)
def _fetch_injuries():
    """ESPN injury report. Raises on any failure (or an empty feed) so a bad result is never cached."""
    url = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries"
    resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
    resp.raise_for_status()
    r = resp.json()
    data = {}
    for team_obj in r.get("injuries", []):
        t_name = team_obj.get("displayName", "")
        items = []
        for inj in team_obj.get("injuries", []):
            status = str(inj.get("status", "")).strip()
            if status.lower() in ["out", "doubtful", "questionable"]:
                ath = inj.get("athlete", {})
                name = ath.get("shortName") or ath.get("displayName", "Unknown")
                pos = ath.get("position", {}).get("abbreviation", "")
                items.append({"name": name, "pos": pos, "status": status, "id": ath.get("id"), "date": str(inj.get("date", "")),
                              "note": str(inj.get("shortComment") or inj.get("longComment") or "").strip()[:220]})
        data[t_name] = items
    if not data:
        raise ValueError("empty injury feed")
    return data

def load_espn_injuries():
    """Fail-soft wrapper: returns {} on failure, remembers the failure for 60 seconds so reruns stay fast."""
    if _time.time() - st.session_state.get("_inj_fail", 0.0) < 60.0:
        return {}
    try:
        return _fetch_injuries()
    except Exception:
        st.session_state["_inj_fail"] = _time.time()
        return {}

TEAM_ABBRS = {
    "Arizona": ["ARI"], "Atlanta": ["ATL"], "Baltimore": ["BAL"], "Buffalo": ["BUF"], "Carolina": ["CAR"],
    "Chicago": ["CHI"], "Cincinnati": ["CIN"], "Cleveland": ["CLE"], "Dallas": ["DAL"], "Denver": ["DEN"],
    "Detroit": ["DET"], "Green Bay": ["GB", "GNB"], "Houston": ["HOU"], "Indianapolis": ["IND"],
    "Jacksonville": ["JAX", "JAC"], "Kansas City": ["KC", "KAN"], "Las Vegas": ["LV", "LVR", "OAK"],
    "LA Chargers": ["LAC", "SD"], "LA Rams": ["LA", "LAR"], "Miami": ["MIA"], "Minnesota": ["MIN"],
    "New England": ["NE", "NWE"], "New Orleans": ["NO", "NOR"], "NY Giants": ["NYG"], "NY Jets": ["NYJ"],
    "Philadelphia": ["PHI"], "Pittsburgh": ["PIT"], "San Francisco": ["SF", "SFO"], "Seattle": ["SEA"],
    "Tampa Bay": ["TB", "TAM"], "Tennessee": ["TEN"], "Washington": ["WAS", "WSH"]
}
_NAME_SUFFIXES = {"jr", "sr", "ii", "iii", "iv", "v"}

def _norm_name(s):
    s = re.sub(r"[.'’]", "", str(s).lower()).replace(",", " ")
    return " ".join(t for t in s.split() if t not in _NAME_SUFFIXES)

@st.cache_data(ttl=21600, show_spinner=False)
def load_snap_counts():
    """Free nflverse snap counts. Tries CSV then Parquet, one attempt each; raises with the real reason so failures are never cached."""
    now = datetime.now()
    season = now.year if now.month >= 8 else now.year - 1
    base = f"https://github.com/nflverse/nflverse-data/releases/download/snap_counts/snap_counts_{season}"
    cols = ["game_type", "week", "player", "position", "team", "offense_snaps", "offense_pct", "defense_snaps", "defense_pct"]
    errors = []
    for ext in ("csv", "parquet"):
        for attempt in range(1):
            try:
                resp = requests.get(f"{base}.{ext}", headers={"User-Agent": "Mozilla/5.0"}, timeout=15, allow_redirects=True)
                resp.raise_for_status()
                if ext == "csv":
                    df = pd.read_csv(StringIO(resp.content.decode("utf-8", errors="replace")))
                else:
                    df = pd.read_parquet(BytesIO(resp.content))
                df = df[[c for c in cols if c in df.columns]].copy()
                need = {"week", "player", "team"}
                if not need.issubset(df.columns) or df.empty:
                    raise ValueError("file has no usable rows/columns")
                for c in ["offense_snaps", "offense_pct", "defense_snaps", "defense_pct"]:
                    if c not in df.columns:
                        df[c] = 0
                if "game_type" in df.columns:
                    df = df[df["game_type"] == "REG"].copy()
                df["pnorm"] = df["player"].map(_norm_name)
                return df
            except Exception as ex:
                errors.append(f"{ext}: {type(ex).__name__} {str(ex)[:60]}")
    raise RuntimeError(" | ".join(errors[-2:]))

def player_snap_profile(df, short_name, abbrs):
    """Games played, games missed since his last snap, and recent snap share for one player."""
    team_df = df[df["team"].isin(abbrs)]
    if team_df.empty:
        return None
    toks = _norm_name(short_name).split()
    if len(toks) < 2:
        return None
    first_i, last_part = toks[0][0], " ".join(toks[1:])
    names = team_df["pnorm"]
    mine = team_df[names.str.startswith(first_i) & names.str.endswith(last_part)]
    team_weeks = sorted(team_df["week"].dropna().unique())
    snaps = mine["offense_snaps"].fillna(0) + mine["defense_snaps"].fillna(0)
    played = mine[snaps > 0]
    if played.empty:
        return {"games": 0, "missed": len(team_weeks), "share": None}
    last_week = played["week"].max()
    missed = sum(1 for w in team_weeks if w > last_week)
    pct = played.sort_values("week").tail(6)[["offense_pct", "defense_pct"]].fillna(0).max(axis=1)
    share = float(pct.mean())
    share = share * 100.0 if share <= 1.5 else share
    return {"games": int(len(played)), "missed": int(missed), "share": round(share, 0)}

def _role_from_share(share):
    if share is None:
        return None
    return "starter" if share >= 60 else ("rotation" if share >= 30 else "depth")

def _nfl_effective_date(team_full, q):
    """v67: ESPN re-dates an entry when game-day inactives post. Keep the earliest date this server saw for (team, player, status);
    a date more than 6 days newer than the stored one is treated as a new episode."""
    seen = _nba_first_seen_store()
    key = ("NFL", str(team_full), str(q.get("name")), str(q.get("status")).lower())
    cur, prev = q.get("date"), seen.get(key)
    a_cur = _age_hours(cur)
    if prev is None:
        seen[key] = cur
        return cur, False
    a_prev = _age_hours(prev)
    if a_prev is not None and a_cur is not None and a_prev - a_cur > 144.0:
        seen[key] = cur
        return cur, False
    if a_prev is not None and (a_cur is None or a_prev > a_cur + 0.05):
        return prev, True
    seen[key] = cur
    return cur, False

def annotate_injuries(plist, team_full=""):
    """Tags each Out/Doubtful player: long (2+ missed games / no snaps), recent (1 missed game), new (played last game), plus snap-share role."""
    out = []
    short_team = ESPN_TO_TEAM.get(team_full, team_full)
    abbrs = TEAM_ABBRS.get(short_team, [])
    snaps_df, err = None, ""
    if any(p["status"].lower() in ["out", "doubtful"] for p in plist):
        fail = st.session_state.get("_snap_fail")
        if fail and _time.time() - fail[0] < 600:
            err = fail[1]
        else:
            try:
                snaps_df = load_snap_counts()
            except Exception as ex:
                err = f"snap-count data unavailable — {str(ex)[:140]}"
                st.session_state["_snap_fail"] = (_time.time(), err)
    for p in plist:
        q = dict(p)
        q["avail"] = "n/a"
        _ed, _rel = _nfl_effective_date(team_full, q) if q["status"].lower() in ["out", "doubtful"] else (q.get("date"), False)
        q["age"], q["relisted"] = _age_hours(_ed), _rel     # v65/v67: report age (hours, first-seen date), used by the power guard, the stress test and the AI facts
        if q["status"].lower() in ["out", "doubtful"]:
            prof = player_snap_profile(snaps_df, q["name"], abbrs) if (snaps_df is not None and abbrs) else None
            if prof is None:
                q["avail"] = "unknown"
                q["why_unknown"] = err or "player not found in snap-count data"
            else:
                q["games"], q["missed"], q["share"] = prof["games"], prof["missed"], prof["share"]
                q["role"] = _role_from_share(prof["share"])
                if prof["games"] == 0 or prof["missed"] >= LONG_TERM_MISSED:
                    q["avail"] = "long"
                elif prof["missed"] >= 1:
                    q["avail"] = "recent"
                else:
                    q["avail"] = "new"
        if q["status"].lower() == "out" and q.get("age") is not None and q["age"] >= NFL_LONG_REPORT_HOURS and q.get("avail") != "long":
            q["avail"], q["long_by_age"] = "long", True      # v66
        out.append(q)
    return out

def _script_rec_core(h_sprd, ou_tot, pace_d, wx_info, inj_net=0.0):
    """Analyzes Vegas line, team pace, AND stadium kickoff weather/rain to recommend Game Script correlation."""
    abs_sprd = abs(h_sprd)
    if wx_info.get("severe_weather"):
        return -0.15, "Run Heavy (-0.15)", f"Stadium weather ({wx_info['rec_lbl']}) forces run-heavy, clock-bleeding script."
    if abs_sprd >= 10.0:
        return -0.25, "Blowout (-0.25)", f"Wide spread ({abs_sprd:.1f} pts) — trailing team passes while leader milks clock."
    if ou_tot >= 49.5 and pace_d <= -0.3 and not wx_info.get("wind_impact"):
        if inj_net <= -1.5:
            return 0.20, "Normal Script (+0.20)", f"High total ({ou_tot}) + fast pace, but injuries cut expected scoring by {abs(inj_net):.1f} pts — Shootout downgraded to standard correlation."
        return 0.35, "Shootout (+0.35)", f"High total ({ou_tot}) + fast pace ({pace_d:+.2f}s) in clean weather — correlated scoring."
    if wx_info.get("wind_impact"):
        wx_desc = wx_info.get("wx_reason_short") or "stadium weather"
        if wx_info.get("wet"):
            return -0.15, "Run Heavy (-0.15)", f"Wet turf / {wx_desc} increases ball-security risk & favors ground-heavy script."
        return -0.15, "Run Heavy (-0.15)", f"Strong dry wind ({wx_desc}) limits the deep passing game & favors a ground-heavy script."
    if ou_tot <= 41.5 or pace_d >= 0.6:
        _bits = []
        if ou_tot <= 41.5:
            _bits.append(f"low total ({ou_tot})")
        if pace_d >= 0.6:
            _bits.append(f"slow pace ({pace_d:+.2f}s)")
        return -0.15, "Run Heavy (-0.15)", f"{' + '.join(_bits).capitalize()} — ball-control script."
    return 0.20, "Normal Script (+0.20)", f"Balanced line ({abs_sprd:.1f} sprd / {ou_tot} O/U) & clean conditions — standard correlation."

LONG_TERM_MISSED = 2   # missed this many straight games = already reflected in Last-3 stats and the line
LOW_TOTAL_GUARD = 41.5  # totals at/below this already price in weather and ball-control scripts

def get_script_rec(h_sprd, ou_tot, pace_d, wx_info, inj_net=0.0):
    """Game-script recommendation plus a low-total double-count note."""
    val, lbl, why = _script_rec_core(h_sprd, ou_tot, pace_d, wx_info, inj_net)
    if ou_tot <= LOW_TOTAL_GUARD and (wx_info.get("severe_weather") or wx_info.get("wind_impact")):
        why += f" Total is already low ({ou_tot}) — the line likely prices in this weather, so don't stack extra deductions."
    return val, lbl, why

OL_POS = ["OL", "OT", "OG", "C", "LT", "RT", "LG", "RG", "T", "G"]
SKILL_POS = ["WR", "RB", "TE", "FB"]
DEF_POS = ["CB", "DE", "LB", "OLB", "ILB", "MLB", "EDGE", "DT", "NT", "S", "FS", "SS", "DB", "DL"]
EDGE_STAR_POS = ["OLB", "EDGE", "DE", "CB"]

def _suggest_core(inj_list):
    if not inj_list:
        return "Healthy (0.0)", "No Out/Questionable players listed."
    out_players = [p for p in inj_list if p["status"].lower() in ["out", "doubtful"]]
    q_players = [p for p in inj_list if p["status"].lower() == "questionable"]

    qb_out = [p for p in out_players if p["pos"] == "QB"]
    skill_out = [p for p in out_players if p["pos"] in SKILL_POS]
    ol_out = [p for p in out_players if p["pos"] in OL_POS]
    off_out = skill_out + ol_out
    def_out = [p for p in out_players if p["pos"] in DEF_POS]

    if qb_out:
        return "QB1 Out — Priced In (0.0 | +15% SD)", f"QB {qb_out[0]['name']} Out (Late Scratch if unpriced)."
    off_core = [p for p in off_out if p.get("role") != "rotation"]      # v68: rotation-level offensive players don't block the defender preset
    if len(def_out) >= 2 and len(off_core) == 0:
        _rot = f" Ignored rotation-level offensive player(s): {', '.join(p['name'] for p in off_out[:2])}." if off_out else ""
        return "Def Starters Out — Priced In (+0.5 Opp)", f"{len(def_out)} defenders Out (+0.5 opp; +2.0 if late scratch).{_rot}"
    eff_ol = [p for p in ol_out if p.get("role") != "rotation"]
    eff_skill = [p for p in skill_out if p.get("role") != "rotation"]
    if len(skill_out) >= 1 and len(eff_skill) + len(eff_ol) >= 2:
        return "Multiple Starters Out (-3.0 Off)", f"{len(eff_skill) + len(eff_ol)} offensive starters Out incl. skill player (Healthy if already priced)."
    if len(skill_out) == 0 and len(eff_ol) >= 2:
        n_known = sum(1 for p in eff_ol if p.get("role"))
        n_start = sum(1 for p in eff_ol if p.get("role") == "starter")
        names = ', '.join(p['name'] for p in eff_ol[:3])
        if n_known:
            return "Multiple OL Out (-1.5 Off)", f"{names} Out — {n_start} of {len(eff_ol)} confirmed starters by snap share; apply -1.5 only if they are unpriced (Healthy if already priced)."
        return "Multiple OL Out (-1.5 Off)", f"{names} Out — snap shares unavailable, so verify starter vs. depth; apply -1.5 only if multiple true starters are unpriced (Healthy if already priced)."
    if skill_out:
        p = skill_out[0]
        if p.get("role") == "starter":
            return "WR1 / RB1 Out (-1.5 Off)", f"{p['pos']} {p['name']} Out — heavy-usage starter ({p.get('share'):.0f}% of snaps); use -1.5 unless already priced in."
        return "Skill Depth Player Out (-0.5 Off)", f"{p['pos']} {p['name']} Out — " + (f"rotational/depth role ({p.get('share'):.0f}% of snaps), so -0.5." if p.get("share") is not None else "snap share unknown, so start at -0.5; upgrade to WR1 / RB1 Out (-1.5) only if he is a top starter and it is not priced in.")
    if ol_out:
        p = max(ol_out, key=lambda x: x.get("share") or 0)
        others = [o for o in ol_out if o is not p]
        extra = f" Also out: {', '.join(o['name'] for o in others[:2])} (rotation) — minimal added impact." if others else ""
        if p.get("role") == "starter":
            return "OL Starter Out (-0.5 Off)", f"{p['pos']} {p['name']} Out — confirmed starter ({p['share']:.0f}% of snaps); small impact, use -0.5 unless already priced in.{extra}"
        if p.get("role") == "rotation":
            return "Healthy (0.0)", f"{p['pos']} {p['name']} Out — rotation lineman ({p['share']:.0f}% of snaps), negligible impact.{extra}"
        return "OL Starter Out (-0.5 Off)", f"{p['pos']} {p['name']} Out — snap share unavailable, so verify starter vs. depth; leave Healthy (0.0) if backup or already priced in."
    if def_out:
        p = def_out[0]
        if p["pos"] in EDGE_STAR_POS:
            return "Def Starters Out — Priced In (+0.5 Opp)", f"{p['pos']} {p['name']} Out (+0.5 opp; step up to CB1 / Edge / LB Out +1.5 only if he is a top defender and it is a late scratch)."
        lb_note = " ESPN sometimes lists edge rushers as LB — if he is a top pass rusher, treat him as Edge." if p["pos"] == "LB" else ""
        return "Def Starters Out — Priced In (+0.5 Opp)", f"{p['pos']} {p['name']} Out (+0.5 opp; +1.5 if late).{lb_note}"
    if q_players:
        return "Healthy (0.0)", f"{len(q_players)} Questionable — monitor pregame."
    return "Healthy (0.0)", "No key starters ruled out."


def _avail_txt(p):
    name = f"{p['pos']} {p['name']}"
    share = f", {p['share']:.0f}% of snaps" if p.get("share") is not None else ""
    if p.get("games") == 0:
        return f"{name} (no snaps this season)"
    if p.get("missed"):
        return f"{name} (missed {p['missed']} straight game{'s' if p['missed'] != 1 else ''}{share})"
    return f"{name} (played last game{share})"

def suggest_preset(inj_list):
    """Uses snap-count history: long-term absences and low-snap depth players are already in stats / negligible."""
    if not inj_list:
        return _suggest_core(inj_list)
    is_out = lambda p: p["status"].lower() in ["out", "doubtful"]
    qb_out = [p for p in inj_list if is_out(p) and p.get("pos") == "QB"
              and (p.get("role") in ("starter", "rotation") or p.get("avail") == "unknown")]    # v61: no snap history (backup / QB3) is NOT QB1
    if qb_out:
        return ("QB1 Out — Priced In (0.0 | +15% SD)",
                f"QB {qb_out[0]['name']} is out, so a backup QB starts. The line already reflects the downgrade — "
                f"use this option only for the +15% variance. Pick Late Scratch only if the news broke after the line.")
    long_out = [p for p in inj_list if is_out(p) and p.get("avail") == "long"]
    depth_out = [p for p in inj_list if is_out(p) and p.get("role") == "depth" and p.get("avail") != "long"]
    recent_out = [p for p in inj_list if is_out(p) and p.get("avail") == "recent" and p.get("role") != "depth"]
    unknown_out = [p for p in inj_list if is_out(p) and p.get("avail") == "unknown"]
    ignored_ids = {id(p) for p in long_out + depth_out}
    active = [p for p in inj_list if id(p) not in ignored_ids]
    preset, reason = _suggest_core(active)
    _STALE = "verify starter vs. depth; leave Healthy (0.0) if backup or already priced in."
    for _p in active:
        if _p.get("role") == "starter" and _p.get("share") is not None and _STALE in reason:
            reason = reason.replace(_STALE, f"confirmed starter ({_p['share']:.0f}% of snaps) — use unless already priced in.")
    if not any(is_out(p) for p in active):
        if long_out:
            names = ", ".join(_avail_txt(p) for p in long_out[:3])
            return "Long-Term Out — Already in Stats (0.0)", f"{names} — absent for weeks, already reflected in season / Last-3 stats, so no extra adjustment."
        if depth_out:
            names = ", ".join(_avail_txt(p) for p in depth_out[:3])
            return "Healthy (0.0)", f"{names} — low snap share, negligible impact on the game."
    if long_out:
        reason += f" Ignored long-term absence already in stats: {', '.join(_avail_txt(p) for p in long_out[:3])}."
    if depth_out:
        reason += f" Ignored low-snap depth player(s): {', '.join(_avail_txt(p) for p in depth_out[:3])}."
    if recent_out:
        _m = max(p.get("missed", 0) for p in recent_out)
        reason += f" Missed {_m} recent game{'s' if _m != 1 else ''} — partly in Last-3 stats."
    if unknown_out:
        reason += " Couldn't verify his snap history — check if it's a long-term injury."
    return preset, reason

def _apply_injury_rec(sel_key, preset):
    st.session_state[sel_key] = preset

def render_team_injury_box(team_short, inj_data, sel_key=None, plist=None):
    full_name = TEAM_TO_ESPN.get(team_short, team_short)
    if plist is None:
        plist = annotate_injuries(inj_data.get(full_name, []), full_name)
    rec_preset, rec_reason = suggest_preset(plist)

    if not plist:
        body = "Clean — no Out/Questionable players listed."
    else:
        rows = []
        for p in plist[:5]:
            cls = "badge-out" if p["status"].lower() in ["out", "doubtful"] else "badge-q"
            tag = "OUT" if p["status"].lower() == "out" else ("DBT" if p["status"].lower() == "doubtful" else "Q")
            avail_tag = {"long": " (long-term)", "recent": " (missed recent games)", "new": " (new)"}.get(p.get("avail"), "")
            if p.get("role") and p.get("avail") in ("new", "recent"):
                avail_tag = avail_tag[:-1] + f" · {p['role']}, {p['share']:.0f}% snaps)"
            elif p.get("avail") == "long" and p.get("share") is not None:
                avail_tag = f" (long-term · {p['share']:.0f}% snaps before)"
            rows.append(f"<span class='{cls}'>[{tag}]</span> {p['pos']} {p['name']}{avail_tag}")
        more = f" (+{len(plist)-5} more)" if len(plist) > 5 else ""
        body = f"{' · '.join(rows)}{more}"

    html = (
        f"<div class='live-card'>"
        f"<div class='live-card-hdr'>🏥 {team_short} Live Injury Report</div>"
        f"<div class='live-body'>{body}</div>"
        f"<span class='live-pick'>💡 Suggested (optional): {rec_preset}</span> <span class='live-body'>— {rec_reason}</span>"
        f"</div>"
    )
    st.markdown(html, unsafe_allow_html=True)
    if sel_key and st.session_state.get(sel_key, "Healthy (0.0)") != rec_preset:
        st.button("✅ Use recommendation (optional)", key=f"use_rec_{sel_key}", on_click=_apply_injury_rec,
                  args=(sel_key, rec_preset), use_container_width=True)
    if any(p.get("avail") == "unknown" for p in plist):
        _why = next((p.get("why_unknown") for p in plist if p.get("avail") == "unknown"), "")
        st.caption(f"Couldn't verify a player's snap history ({_why}) — if it's been weeks, leave Healthy (0.0) — it's likely already in the line.")

NFL_REG_WEIGHT = 0.5    # v61: red-zone / turnover regression is noisy and was creating most of an edge on its own, so it is halved...
NFL_REG_CAP = 1.5       # ...and capped at +/-1.5 points per team (both hand-set)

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
            ra = float(np.clip(ra * NFL_REG_WEIGHT, -NFL_REG_CAP, NFL_REG_CAP))
            rh = float(np.clip(rh * NFL_REG_WEIGHT, -NFL_REG_CAP, NFL_REG_CAP))

    return ok, round(ap, 1), round(hp, 1), asd, hsd, pdlt, round(ra, 2), round(rh, 2)

# ===================== GAMELOG ENGINE (v24) =====================
LOG_COLS = [
    "ID", "Game Date", "Week", "Matchup", "Away", "Home", "Favorite", "Home Spread", "Vegas Total",
    "Sim Away Score", "Sim Home Score", "Sim Spread", "Sim Total",
    "Away Win %", "Home Win %", "ML Pick", "ML Fair Odds",
    "Away Cover %", "Home Cover %", "Over %", "Under %",
    "Spread Side", "Spread Pick", "Spread Pick %", "Spread Tier",
    "Total Side", "Total Pick", "Total Pick %", "Total Tier",
    "Best Play", "Best Tier",
    "Spread Pick % Full", "Spread Tier Full", "Total Pick % Full", "Total Tier Full", "Best Play % Full", "Best Tier Full",
    "Wind Setting", "Script Setting", "Away Injury", "Home Injury", "AI Verdict", "Pwr Wt %",
    "Final Away", "Final Home", "ML Result", "Spread Result", "Total Result",
    "Closing Spread", "Closing Total", "Spread CLV", "Total CLV",
    "Status", "Logged At"
]

def _tier_of(p):
    return 1 if p >= 56.0 else (2 if p >= 53.5 else 3)

# ===================== v57: POWER-BLEND GUARD + GAMELOG TOOLS =====================
POWER_BASE_W = 0.15     # normal weight of the TeamRankings power blend (the market gets the other 85%)

NBA_LOST_OLD_HOURS = 72.0   # v64: an absence this old is already in the line and partly in Last-3 stats
NBA_LOST_OLD_W = 0.5        # v64: so it counts half toward the power-blend guard (hand-set guess)
NBA_STRESS_KEEP = 0.5       # stress test keeps this share of an injury preset
NBA_STRESS_KEEP_FRESH = 0.75  # v64: ...but 75% when a star/starter absence is under 3h old (real unpriced news; hand-set guess)

def _nba_trade_names(plist):
    return [p.get("name") for p in (plist or []) if p.get("trade")]

def _nba_fresh_news(plist):
    return any(p.get("breaking") and p.get("role") in ("star", "starter") and p.get("status") in ("Out", "Doubtful") and not p.get("trade")
               for p in (plist or []))

def _nba_lost_impact(plist):
    """0..1. Out/Doubtful players who are NOT long-term (their absence is not already in the season stats) and play real minutes.
    Minutes lost / 240, divided by 0.20 (20% of the team's minutes = full impact). v64: trade-pending players are skipped, and an absence
    72h+ old counts half."""
    mins = 0.0
    for p in plist or []:
        if p.get("trade"):
            continue
        if p.get("status") in ("Out", "Doubtful") and p.get("avail") != "long" and p.get("role") in ("star", "starter", "rotation"):
            try:
                _w = NBA_LOST_OLD_W if (p.get("age") is not None and p["age"] >= NBA_LOST_OLD_HOURS) else 1.0
                mins += float(p.get("mpg") or 0.0) * _w
            except (TypeError, ValueError):
                pass
    return float(min(1.0, mins / 240.0 / 0.20))

NFL_LONG_REPORT_HOURS = 720.0   # v66: an Out report 30+ days old is a long-term absence already in the stats
NFL_LOST_OLD_HOURS = 48.0   # v65: NFL lines absorb a report within about two days (hand-set guess)
NFL_LOST_OLD_W = 0.5        # v65: so an older non-QB absence counts half toward the power-blend guard
NFL_STRESS_KEEP = 0.5       # stress test keeps this share of an injury preset
NFL_STRESS_KEEP_FRESH = 0.75  # v65: ...but 75% when a starter's absence is under 3h old (real unpriced news; hand-set guess)

def _nfl_fresh_news(plist):
    """A starter (or QB1) ruled Out / Doubtful in the last 3 hours, and not a long-term absence."""
    for p in plist or []:
        if str(p.get("status", "")).lower() not in ("out", "doubtful") or p.get("avail") == "long":
            continue
        a = p.get("age")
        if a is not None and a <= NBA_BREAKING_HOURS and (p.get("role") == "starter" or (p.get("pos") == "QB" and p.get("role") in ("starter", "rotation"))):
            return True
    return False

def _nfl_lost_impact(plist):
    """0..1. QB1 out = 1.0; skill / OL starter 0.25 (rotation 0.08); defensive starter 0.15 (rotation 0.05). Long-term absences are skipped.
    These values are hand-set guesses, like the injury presets."""
    tot = 0.0
    for p in plist or []:
        if str(p.get("status", "")).lower() not in ("out", "doubtful"):
            continue
        if p.get("avail") == "long":
            continue
        pos, role = p.get("pos"), p.get("role")
        _w = NFL_LOST_OLD_W if (pos != "QB" and p.get("age") is not None and p["age"] >= NFL_LOST_OLD_HOURS) else 1.0     # v65
        if pos == "QB":
            if role in ("starter", "rotation") or p.get("avail") == "unknown":
                tot += 1.0
            continue
        if role not in ("starter", "rotation"):
            continue
        if pos in OL_POS or pos in SKILL_POS:
            tot += (0.25 if role == "starter" else 0.08) * _w
        elif pos in DEF_POS:
            tot += (0.15 if role == "starter" else 0.05) * _w
    return float(min(1.0, tot))

def _power_weight(*lost):
    """One weight per game: the lower of the teams' weights, because a team's expected score uses its own offense AND the opponent's defense."""
    worst = max([float(x) for x in lost] + [0.0])
    return round(max(0.0, POWER_BASE_W * (1.0 - min(1.0, worst))), 4)

def _power_note(pw, items):
    if pw >= POWER_BASE_W - 0.0005:
        return ""
    det = ", ".join(f"{n} {l * 100:.0f}%" for n, l in items if l > 0)
    return (f"Power blend reduced to {pw * 100:.0f}% (normal {POWER_BASE_W * 100:.0f}%) because of lost impact from injuries ({det}). "
            f"Season ratings likely overstate the injured team, so the sim leans more on the market.")

def _tip_warn(dt_utc):
    """Warn when the game is about to start (or already has): the line and injuries may have moved."""
    try:
        mins = (dt_utc - datetime.now(ZoneInfo("UTC"))).total_seconds() / 60.0
    except Exception:
        return
    if mins < 0:
        st.error("⏱️ This game has already tipped off / kicked off — lines and injury news are live, so don't rely on these inputs.")
    elif mins <= 15:
        st.warning(f"⏱️ Starts in about {max(0, round(mins))} min — re-check the live line and injury news before betting.")

NBA_INJ_TOTAL_PASS = 0.5   # v60: same idea for NBA injury presets (1.0 = old behavior, 0.0 = margin only). Hand-set guess.
NFL_INJ_TOTAL_PASS = 0.5   # v59: share of an injury preset's effect on the COMBINED score that is kept (1.0 = old behavior, 0.0 = margin only). Hand-set guess.

def _split_total_effect(a_net, h_net, p=NFL_INJ_TOTAL_PASS):
    """Keeps the MARGIN effect (a_net - h_net) exactly and scales the effect on the combined total (a_net + h_net) by p."""
    m = a_net - h_net
    t = (a_net + h_net) * p
    return (t + m) / 2.0, (t - m) / 2.0

def _eff_probs(r):
    """v63: per-side stress-tested probability = the lower of the full model and the 'hand-set adjustments halved' run."""
    def g(k, h):
        return min(r[k], r[h]) if r.get(h) is not None else r[k]
    return g("ac", "ac_h"), g("hc", "hc_h"), g("ov", "ov_h"), g("un", "un_h")

def _game_started(dt_utc):
    try:
        return (dt_utc - datetime.now(ZoneInfo("UTC"))).total_seconds() < 0
    except Exception:
        return False

LEAN_MIN = 52.9   # v66: stress-tested probability where a Tier 3 play becomes a small "Tier 2b Lean" (hand-set; break-even is 52.4%)

def _gate_tier(bp, bp_half, started=False, adj_names=None):
    """v62: (tier, label, why). `bp` is the FULL-model win probability; the tier and the card use the LOWER of it and the stress-tested one
    (hand-set adjustments halved), so a play that exists only because of guessed rest / injury / weather / regression numbers is not Tier 1 or 2."""
    labels = {1: "Tier 1 · Strong Play (56%+)", 2: "Tier 2 · Playable Lean (53.5–55.9%)", 3: "Tier 3 · Pass (<53.5%)"}
    if started:
        return 3, labels[3], "Game already started — not a pre-game play."
    eff = bp if bp_half is None else min(bp, bp_half)
    edge = eff - 52.4
    raw_t, t = _tier_of(bp), _tier_of(eff)
    adj = " and ".join(adj_names) if adj_names else "hand-set adjustments"
    full_txt = "" if bp_half is None or abs(bp - eff) < 0.05 else f" (full model {bp:.1f}%, shown lower after halving the {adj})"
    if t == 3 and eff >= LEAN_MIN:
        why = (f"Stress-tested {eff:.1f}% beats -110 break-even (52.4%) by +{edge:.1f}% but is under the 53.5% playable line — a small Lean "
               f"(small stake at most; the GameLog tracks Leans separately){full_txt}.")
        return 3, "Tier 2b · Lean (52.9–53.5%)", why
    if t == 1:
        why = f"Stress-tested {eff:.1f}% clears the 56.0% Tier 1 threshold and beats -110 break-even (52.4%) by +{edge:.1f}%{full_txt}."
    elif t == 2:
        why = f"Stress-tested {eff:.1f}% beats -110 break-even (52.4%) by +{edge:.1f}%, sitting in the playable Tier 2 range{full_txt}."
        if raw_t < t:
            why += f" Full model alone would be Tier {raw_t}."
    elif raw_t < 3:
        why = (f"Downgraded to Tier 3: the full model's {bp:.1f}% falls to {eff:.1f}% after halving the {adj}, "
               f"so this edge depends on hand-set numbers, not data.")
    else:
        why = f"Below the 53.5% playable threshold ({edge:+.1f}% vs break-even) — tight market line, recommend pass."
    return t, labels[t], why

def _render_gap_info(r, disp=None):
    """Shows where the model-vs-Vegas gap comes from and warns when a Tier 1 play rests mostly on the power blend."""
    d = disp or (lambda x: x)
    p, a = r.get("pwr_shift_h"), r.get("adj_shift_h")
    if p is None or a is None:
        return
    pw = float(r.get("pwr_w", POWER_BASE_W))
    if r.get("bp_half") is not None:
        _hn = " and ".join(r.get("half_names") or []) or "hand-set adjustments"
        st.caption(f"🧪 Stress test: {r['bb']} is {r.get('bp_full', r['bp']):.1f}% in the full model and {r['bp_half']:.1f}% with the {_hn} halved. "
                   f"The bet card and tier use the lower number ({r['bp']:.1f}%).")
    st.caption(f"🔎 Where the gap vs Vegas comes from (home-margin points; + favors {d(r['ht'])}, − favors {d(r['at'])}): "
               f"power blend {p:+.1f} (weight {pw * 100:.0f}%), rest / injury / other cards {a:+.1f}.")
    tot = abs(p) + abs(a)
    if r.get("tier_num") == 1 and abs(p) >= 0.8 and tot > 0 and abs(p) / tot >= 0.6:
        st.warning("⚠️ This Tier 1 play comes mostly from the power blend (season-long ratings). Check both teams' injuries and recent lineups "
                   "before relying on it — the ratings may not describe tonight's roster.")

# ----- GameLog auto-save (server temp folder: survives a browser refresh, not a redeploy) -----
_GL_FILES = {"gamelog": "nfl", "nba_gamelog": "nba"}
_GL_TEXT_COLS = ["ML Result", "Spread Result", "Total Result", "Week", "Wind Setting", "Script Setting", "Away Injury", "Home Injury", "AI Verdict"]

def _gl_path(k):
    return os.path.join(tempfile.gettempdir(), f"degen_sim_lab_{_GL_FILES[k]}_gamelog.csv")

def _gl_norm(df):
    df = df.copy()
    for c in LOG_COLS:
        if c not in df.columns:
            df[c] = None
    df = df[LOG_COLS]
    return df.fillna({c: "" for c in _GL_TEXT_COLS})

def _gl_boot():
    """Once per session: if a log is empty and a saved copy exists, load it."""
    if st.session_state.get("_gl_booted"):
        return
    st.session_state["_gl_booted"] = True
    for k in _GL_FILES:
        cur = st.session_state.get(k)
        if cur is not None and len(cur):
            continue
        try:
            p = _gl_path(k)
            if os.path.exists(p) and os.path.getsize(p) > 0:
                df = pd.read_csv(p)
                if len(df):
                    st.session_state[k] = _gl_norm(df)
        except Exception:
            pass

def _gl_save():
    if not st.session_state.get("_gl_booted"):
        return
    for k in _GL_FILES:
        df = st.session_state.get(k)
        if df is None or list(df.columns) != LOG_COLS:
            continue
        try:
            df.to_csv(_gl_path(k), index=False)
        except Exception:
            pass

def _log_persist_note():
    st.caption("💾 The log auto-saves on the server, so a browser refresh won't lose it — but an app restart or redeploy can. Export the CSV regularly.")

def render_clv_box(LK, kp):
    """Enter the closing spread / total for a logged game; stores closing-line value (positive = you beat the close)."""
    df = st.session_state.get(LK)
    if df is None or len(df) == 0:
        return
    with st.expander("📉 Closing line & CLV (optional)"):
        st.caption("Enter the closing home spread and total after the game starts. CLV > 0 means the number you logged beat the close.")
        ids = list(df["ID"])
        lbl = {rw["ID"]: f"{rw['Game Date']} · {rw['Matchup']}" for _, rw in df.iterrows()}
        sel = select_only(st, "Game", ids, format_func=lambda x: lbl[x], key=f"{kp}_clv_sel")
        row = df[df["ID"] == sel].iloc[0]
        c1, c2 = st.columns(2)
        cs = c1.number_input("Closing home spread", step=0.5, format="%.1f", value=float(row["Home Spread"]), key=f"{kp}_clv_s_{sel}")
        ct = c2.number_input("Closing total", step=0.5, format="%.1f", value=float(row["Vegas Total"]), key=f"{kp}_clv_t_{sel}")
        if st.button("💾 Save closing line", use_container_width=True, key=f"{kp}_clv_btn"):
            hs, tot = float(row["Home Spread"]), float(row["Vegas Total"])
            sp_clv = (hs - cs) if row["Spread Side"] == "Home" else (cs - hs)
            tt_clv = (ct - tot) if row["Total Side"] == "Over" else (tot - ct)
            ix = st.session_state[LK].index[st.session_state[LK]["ID"] == sel][0]
            st.session_state[LK].loc[ix, ["Closing Spread", "Closing Total", "Spread CLV", "Total CLV"]] = [
                float(cs), float(ct), round(sp_clv, 1), round(tt_clv, 1)
            ]
            st.rerun()

def render_calibration_box(LK):
    """Predicted vs actual hit rate by tier, a Brier score and average CLV, from graded picks."""
    df = st.session_state.get(LK)
    if df is None or len(df) == 0:
        return
    recs = []
    for _, rw in df[df["Status"] == "Graded"].iterrows():
        for tc, pc, rc in (("Spread Tier", "Spread Pick %", "Spread Result"), ("Total Tier", "Total Pick %", "Total Result")):
            if rw[rc] in ("HIT", "MISS"):
                try:
                    recs.append((int(rw[tc]), float(rw[pc]), 1.0 if rw[rc] == "HIT" else 0.0))
                except (TypeError, ValueError):
                    pass
    with st.expander("📊 Calibration & CLV summary (graded picks)"):
        if not recs:
            st.caption("Grade a few games and this fills in: predicted vs actual hit rate by tier, plus a Brier score.")
        else:
            d = pd.DataFrame(recs, columns=["Tier", "P", "Hit"])
            rows = [{"Tier": f"Tier {int(tr)}", "Picks": len(g), "Predicted %": round(g["P"].mean(), 1), "Actual %": round(g["Hit"].mean() * 100.0, 1)}
                    for tr, g in d.groupby("Tier")]
            rows.append({"Tier": "All", "Picks": len(d), "Predicted %": round(d["P"].mean(), 1), "Actual %": round(d["Hit"].mean() * 100.0, 1)})
            st.dataframe(pd.DataFrame(rows).set_index("Tier"), use_container_width=True)
            brier = float(((d["P"] / 100.0 - d["Hit"]) ** 2).mean())
            st.caption(f"Brier score {brier:.3f} (0.250 = a coin flip; lower is better). Under about 100 picks these rates are noisy.")
        cut = []
        for _, rw in df[df["Status"] == "Graded"].iterrows():
            for tc, tf, rc in (("Spread Tier", "Spread Tier Full", "Spread Result"), ("Total Tier", "Total Tier Full", "Total Result")):
                try:
                    if rw[rc] in ("HIT", "MISS") and int(rw[tf]) < 3 and int(rw[tc]) == 3:
                        cut.append(1.0 if rw[rc] == "HIT" else 0.0)
                except (TypeError, ValueError):
                    pass
        if cut:
            st.caption(f"✂️ Plays the stress test cut from Tier 1/2 to Tier 3: {len(cut)} graded, {sum(cut) / len(cut) * 100.0:.0f}% hit (break-even is 52.4%). "
                       f"If this stays well above 52.4% over 100+ plays, the stress-test haircut is too strict; if it sits near or below, leave it.")
        else:
            st.caption("✂️ No graded plays yet that the stress test cut from Tier 1/2 — log every game (including passes) so this fills in.")
        lean = []
        for _, rw in df[df["Status"] == "Graded"].iterrows():
            for tc, pc, rc in (("Spread Tier", "Spread Pick %", "Spread Result"), ("Total Tier", "Total Pick %", "Total Result")):
                try:
                    if rw[rc] in ("HIT", "MISS") and int(rw[tc]) == 3 and LEAN_MIN <= float(rw[pc]) < 53.5:
                        lean.append(1.0 if rw[rc] == "HIT" else 0.0)
                except (TypeError, ValueError):
                    pass
        if lean:
            st.caption(f"🟡 Tier 2b Leans (52.9–53.5%): {len(lean)} graded, {sum(lean) / len(lean) * 100.0:.0f}% hit (break-even is 52.4%). Under about 100 Leans this is noise.")
        else:
            st.caption("🟡 No graded Tier 2b Leans yet.")
        sc = pd.to_numeric(df["Spread CLV"], errors="coerce").dropna()
        tc_ = pd.to_numeric(df["Total CLV"], errors="coerce").dropna()
        if len(sc) or len(tc_):
            st.caption(f"Average closing-line value: spread {sc.mean() if len(sc) else 0.0:+.2f} pts over {len(sc)} games · "
                       f"total {tc_.mean() if len(tc_) else 0.0:+.2f} pts over {len(tc_)} games.")
        else:
            st.caption("No closing lines saved yet — use 📉 Closing line & CLV above.")


def build_log_row(r, game_date):
    hs, a_s = r["hs"], r["as"]
    if hs < 0:
        fav = f"{r['ht']} {hs:+.1f}"
    elif hs > 0:
        fav = f"{r['at']} {a_s:+.1f}"
    else:
        fav = "Pick'em"
    sp_side = "Away" if r["ac"] >= r["hc"] else "Home"
    sp_pick = f"{r['at']} {a_s:+.1f}" if sp_side == "Away" else f"{r['ht']} {hs:+.1f}"
    sp_pct = max(r["ac"], r["hc"])
    sp_eff = min(sp_pct, r.get("ac_h" if r["ac"] >= r["hc"] else "hc_h", sp_pct))     # v58: tier uses the stress-tested probability
    tt_side = "Over" if r["ov"] >= r["un"] else "Under"
    tt_pick = f"{tt_side} {r['ou']}"
    tt_pct = max(r["ov"], r["un"])
    tt_eff = min(tt_pct, r.get("ov_h" if r["ov"] >= r["un"] else "un_h", tt_pct))
    ml_pick = r["at"] if r["aw"] >= r["hw"] else r["ht"]
    ml_odds = r["aml"] if r["aw"] >= r["hw"] else r["hml"]
    return {
        "ID": f"{game_date}|{r['at']}@{r['ht']}",
        "Game Date": game_date,
        "Week": r.get("week", ""),
        "Matchup": f"{r['at']} @ {r['ht']}",
        "Away": r["at"], "Home": r["ht"], "Favorite": fav,
        "Home Spread": r["hs"], "Vegas Total": r["ou"],
        "Sim Away Score": round(r["pa"], 1), "Sim Home Score": round(r["ph"], 1),
        "Sim Spread": round(r["ps"], 1), "Sim Total": round(r["pt"], 1),
        "Away Win %": round(r["aw"], 1), "Home Win %": round(r["hw"], 1),
        "ML Pick": ml_pick, "ML Fair Odds": ml_odds,
        "Away Cover %": round(r["ac"], 1), "Home Cover %": round(r["hc"], 1),
        "Over %": round(r["ov"], 1), "Under %": round(r["un"], 1),
        "Spread Side": sp_side, "Spread Pick": sp_pick, "Spread Pick %": round(sp_eff, 1), "Spread Tier": (3 if r.get("started") else _tier_of(sp_eff)),
        "Total Side": tt_side, "Total Pick": tt_pick, "Total Pick %": round(tt_eff, 1), "Total Tier": (3 if r.get("started") else _tier_of(tt_eff)),
        "Best Play": r["bb"], "Best Tier": r["tier_num"],
        "Spread Pick % Full": round(sp_pct, 1), "Spread Tier Full": (3 if r.get("started") else _tier_of(sp_pct)),
        "Total Pick % Full": round(tt_pct, 1), "Total Tier Full": (3 if r.get("started") else _tier_of(tt_pct)),
        "Best Play % Full": round(float(r.get("bp_full", r["bp"])), 1), "Best Tier Full": (3 if r.get("started") else _tier_of(float(r.get("bp_full", r["bp"])))),
        "Wind Setting": r.get("ctx_wind", ""), "Script Setting": r.get("ctx_script", ""),
        "Away Injury": r.get("ctx_a_inj", ""), "Home Injury": r.get("ctx_h_inj", ""),
        "AI Verdict": r.get("ai_verdict", ""),
        "Pwr Wt %": (round(float(r["pwr_w"]) * 100.0, 1) if r.get("pwr_w") is not None else None),
        "Final Away": None, "Final Home": None,
        "ML Result": "", "Spread Result": "", "Total Result": "",
        "Closing Spread": None, "Closing Total": None, "Spread CLV": None, "Total CLV": None,
        "Status": "Pending", "Logged At": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

def grade_log_row(row, fa, fh):
    if fa == fh:
        ml = "PUSH"
    else:
        winner = row["Away"] if fa > fh else row["Home"]
        ml = "HIT" if row["ML Pick"] == winner else "MISS"
    adj = (fh - fa) + float(row["Home Spread"])
    if adj == 0:
        sp = "PUSH"
    else:
        home_cov = adj > 0
        sp = "HIT" if ((row["Spread Side"] == "Home") == home_cov) else "MISS"
    tot = fa + fh
    ou = float(row["Vegas Total"])
    if tot == ou:
        tt = "PUSH"
    else:
        went_over = tot > ou
        tt = "HIT" if ((row["Total Side"] == "Over") == went_over) else "MISS"
    return ml, sp, tt

def _badge(res):
    m = {"HIT": ("res-hit", "✅ HIT"), "MISS": ("res-miss", "❌ MISS"), "PUSH": ("res-push", "➖ PUSH")}
    cls, txt = m.get(res, ("res-pend", "⏳ PENDING"))
    return f"<span class='res-badge {cls}'>{txt}</span>"

def _tier_pill(t):
    return f"<span class='tier-pill-t{int(t)}'>Tier {int(t)}</span>"

def _tier_record(df, t):
    h = m = p = 0
    for _, rw in df.iterrows():
        for tc, rc in (("Spread Tier", "Spread Result"), ("Total Tier", "Total Result")):
            if int(rw[tc]) == t:
                h += rw[rc] == "HIT"
                m += rw[rc] == "MISS"
                p += rw[rc] == "PUSH"
    return int(h), int(m), int(p)

def _txt(v):
    return "" if (v is None or (not isinstance(v, str) and pd.isna(v))) else str(v)

def render_log_card(rw, wx_label="wind"):
    graded = rw["Status"] == "Graded"
    status = "<span class='res-badge res-hit'>GRADED</span>" if graded else "<span class='res-badge res-pend'>PENDING</span>"
    final = ""
    if graded:
        final = (f"<div class='lg-final'>🏁 Final: <b>{rw['Away']} {int(float(rw['Final Away']))}</b> – "
                 f"<b>{rw['Home']} {int(float(rw['Final Home']))}</b></div>")
    ctx_bits = [_txt(rw.get("Wind Setting")), _txt(rw.get("Script Setting")),
                _txt(rw.get("Away Injury")), _txt(rw.get("Home Injury"))]
    inputs_line = ""
    if any(ctx_bits):
        inputs_line = (f"<div class='lg-sub'>🧪 Inputs: {wx_label} {ctx_bits[0] or '—'} · script {ctx_bits[1] or '—'} · "
                       f"{rw['Away']} {ctx_bits[2] or '—'} · {rw['Home']} {ctx_bits[3] or '—'}</div>")
    _ai = _txt(rw.get("AI Verdict"))
    inputs_line += f"<div class='lg-sub'>🤖 AI: {_ai}</div>" if _ai else ""
    _pw = pd.to_numeric(rw.get("Pwr Wt %"), errors="coerce")
    _sc = pd.to_numeric(rw.get("Spread CLV"), errors="coerce")
    _tc = pd.to_numeric(rw.get("Total CLV"), errors="coerce")
    _bits = []
    if pd.notna(_pw):
        _bits.append(f"⚖️ power weight {float(_pw):.0f}%")
    if pd.notna(_sc):
        _bits.append(f"📉 spread CLV {float(_sc):+.1f}")
    if pd.notna(_tc):
        _bits.append(f"total CLV {float(_tc):+.1f}")
    if _bits:
        inputs_line += f"<div class='lg-sub'>{' · '.join(_bits)}</div>"
    html = (
        f"<div class='lg-card'>"
        f"<div class='lg-top'><div><div class='lg-date'>📅 {rw['Game Date']}{(' · ' + _txt(rw.get('Week'))) if _txt(rw.get('Week')) else ''}</div>"
        f"<div class='lg-match'>{rw['Matchup']}</div></div><div>{status}</div></div>"
        f"<div class='lg-fav'>⭐ Favorite: <b>{rw['Favorite']}</b> · Total <b>{rw['Vegas Total']}</b></div>"
        f"{final}"
        f"{inputs_line}"
        f"<div class='lg-grid'>"
        f"<div class='lg-cell'><div class='lg-lbl'>Sim Score</div><div class='lg-val'>{rw['Sim Away Score']} – {rw['Sim Home Score']}</div></div>"
        f"<div class='lg-cell'><div class='lg-lbl'>Sim Spread (Home)</div><div class='lg-val'>{float(rw['Sim Spread']):+.1f}</div><div class='lg-sub'>Vegas {float(rw['Home Spread']):+.1f}</div></div>"
        f"<div class='lg-cell'><div class='lg-lbl'>Sim Total</div><div class='lg-val'>{rw['Sim Total']}</div><div class='lg-sub'>Vegas {rw['Vegas Total']}</div></div>"
        f"</div>"
        f"<div class='lg-row'><span class='lg-bet'>💰 Moneyline: <b>{rw['ML Pick']}</b> ({rw['ML Fair Odds']}) · "
        f"{rw['Away']} {rw['Away Win %']}% / {rw['Home']} {rw['Home Win %']}%</span>{_badge(rw['ML Result'])}</div>"
        f"<div class='lg-row'><span class='lg-bet'>{_tier_pill(rw['Spread Tier'])} 📏 Spread: <b>{rw['Spread Pick']}</b> · {rw['Spread Pick %']}%</span>{_badge(rw['Spread Result'])}</div>"
        f"<div class='lg-row'><span class='lg-bet'>{_tier_pill(rw['Total Tier'])} 📊 Total: <b>{rw['Total Pick']}</b> · {rw['Total Pick %']}%</span>{_badge(rw['Total Result'])}</div>"
        f"</div>"
    )
    st.markdown(html, unsafe_allow_html=True)

LOG_CSS = """
<style>
.lg-card { background-color:#161b22 !important; border:1px solid #30363d !important; border-left:4px solid #22c55e !important;
  border-radius:12px; padding:11px 13px; margin:8px 0 12px 0; color:#e6edf3 !important; }
.lg-top { display:flex; justify-content:space-between; align-items:flex-start; gap:8px; }
.lg-date { font-size:0.72rem; color:#94a3b8 !important; font-weight:600; }
.lg-match { font-size:1.12rem; font-weight:800; color:#ffffff !important; letter-spacing:-0.01em; }
.lg-fav { font-size:0.78rem; color:#cbd5e1 !important; margin:4px 0 6px 0; }
.lg-fav b, .lg-final b { color:#ffffff !important; }
.lg-final { font-size:0.80rem; color:#e2e8f0 !important; background:#0f172a !important; border-radius:8px; padding:5px 9px; margin-bottom:7px; }
.lg-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:6px; margin:6px 0 8px 0; }
.lg-cell { background:#0f172a !important; border:1px solid #1e293b !important; border-radius:8px; padding:6px 8px; text-align:center; }
.lg-lbl { font-size:0.62rem; color:#94a3b8 !important; text-transform:uppercase; letter-spacing:0.05em; font-weight:700; }
.lg-val { font-size:1.02rem; font-weight:800; color:#7dd3fc !important; }
.lg-sub { font-size:0.65rem; color:#94a3b8 !important; }
.lg-row { display:flex; justify-content:space-between; align-items:center; gap:8px; padding:6px 0; border-top:1px solid #21262d; }
.lg-bet { font-size:0.78rem; color:#e6edf3 !important; line-height:1.4; }
.lg-bet b { color:#ffffff !important; }
.res-badge { display:inline-block; font-size:0.66rem; font-weight:800; padding:3px 9px; border-radius:999px; letter-spacing:0.04em; white-space:nowrap; }
.res-hit  { background:#064e3b !important; color:#6ee7b7 !important; border:1px solid #10b981; }
.res-miss { background:#4c0519 !important; color:#fda4af !important; border:1px solid #f43f5e; }
.res-push { background:#334155 !important; color:#e2e8f0 !important; border:1px solid #64748b; }
.res-pend { background:#422006 !important; color:#fcd34d !important; border:1px solid #f59e0b; }
.sum-card { border-radius:10px; padding:9px 10px; text-align:center; color:#ffffff !important; }
.sum-t1 { background:linear-gradient(135deg,#064e3b,#065f46) !important; border:1.5px solid #10b981; }
.sum-t2 { background:linear-gradient(135deg,#78350f,#92400e) !important; border:1.5px solid #f59e0b; }
.sum-t3 { background:linear-gradient(135deg,#1e293b,#334155) !important; border:1.5px solid #64748b; }
.sum-big { font-size:1.2rem; font-weight:800; color:#ffffff !important; }
.sum-lbl { font-size:0.66rem; color:#e2e8f0 !important; text-transform:uppercase; letter-spacing:0.05em; font-weight:700; }
.sum-sub { font-size:0.70rem; color:#f1f5f9 !important; }
</style>
"""

# ===================== v44 HELPERS: LINES, SLATE, AUTO-GRADE, X POST =====================
DEFAULT_SPREAD, DEFAULT_TOTAL = 0.0, 44.5
NEUTRAL_INJ = "Healthy (0.0)"
PT_ZONE = ZoneInfo("America/Los_Angeles")

def _slate_label(g):
    hs = g.get("home_spread")
    if hs is None:
        fav = "line n/a"
    elif hs < 0:
        fav = f"{g['home']} {hs:+.1f}"
    elif hs > 0:
        fav = f"{g['away']} {-hs:+.1f}"
    else:
        fav = "PK"
    tot = f"O/U {g['total']:.1f}" if g.get("total") is not None else "O/U n/a"
    ko = g["dt"].astimezone(PT_ZONE).strftime("%a %I:%M %p").replace(" 0", " ")
    tail = f"FINAL {g['away_score']}-{g['home_score']}" if g.get("completed") else f"{fav} | {tot}"
    return f"{g['away']} @ {g['home']} · {ko} PT · {tail}"

def _set_lines(away, home):
    """Fills Home Spread / Total from the ESPN slate if posted; otherwise resets to the manual defaults."""
    g = st.session_state.get("_slate_games", {}).get(f"{away}@{home}")
    hs = g.get("home_spread") if g else None
    tt = g.get("total") if g else None
    spr = float(hs) if hs is not None else DEFAULT_SPREAD
    tot = float(tt) if tt is not None else DEFAULT_TOTAL
    st.session_state["spr_in"] = spr
    st.session_state["tot_in"] = tot
    both = hs is not None and tt is not None
    st.session_state["line_src"] = "espn" if both else "manual"
    st.session_state["_line_loaded"] = (spr, tot) if both else None

def _reset_for_matchup(away, home):
    """Clears the previous result and every situational override, then loads the new matchup's line."""
    st.session_state["res"] = None
    st.session_state["wind_sel"] = 0.0
    st.session_state["corr_sel"] = 0.20
    st.session_state["a_inj_sel"] = NEUTRAL_INJ
    st.session_state["h_inj_sel"] = NEUTRAL_INJ
    st.session_state["roof_sel"] = "Closed"
    _set_lines(away, home)

def _on_team_change():
    a, h = st.session_state.get("away_sel"), st.session_state.get("home_sel")
    st.session_state["slate_sel"] = None
    if a and h and a != h:
        _reset_for_matchup(a, h)
    else:
        st.session_state["res"] = None

def _on_slate_change():
    g = st.session_state.get("_slate_games", {}).get(st.session_state.get("slate_sel"))
    if not g:
        return
    st.session_state["away_sel"] = g["away"]
    st.session_state["home_sel"] = g["home"]
    _reset_for_matchup(g["away"], g["home"])

def auto_grade_pending(log_key="gamelog", sport="nfl"):
    """Grades every Pending GameLog row whose game is final on ESPN. Returns (graded, still_pending, feed_reached)."""
    gl = st.session_state[log_key]
    pend = gl[gl["Status"] == "Pending"]
    if pend.empty:
        return 0, 0, True
    dates = []
    for d in sorted({str(x) for x in pend["Game Date"]}):
        try:
            dates.append(datetime.strptime(d, "%Y-%m-%d").date())
        except ValueError:
            continue
    finals, reached = load_final_scores(dates, sport)
    done = 0
    for ix, rw in pend.iterrows():
        f = finals.get((rw["Away"], rw["Home"]))
        if f is None:
            continue
        ml_r, sp_r, tt_r = grade_log_row(rw, int(f[0]), int(f[1]))
        st.session_state[log_key].loc[ix, ["Final Away", "Final Home", "ML Result", "Spread Result", "Total Result", "Status"]] = [
            int(f[0]), int(f[1]), ml_r, sp_r, tt_r, "Graded"
        ]
        done += 1
    return done, len(pend) - done, reached

def _x_len(text):
    """Approximate X weighted length (emoji count double)."""
    return sum(2 if ord(ch) >= 0x1F000 else 1 for ch in text)

def build_tweet(r, week_label="", emoji="🏈", league="NFL"):
    """Copy-ready post, kept under 280 characters."""
    _tag = f"{league} {week_label}".strip() if (week_label or league != "NFL") else ""
    head = f"{emoji} {r['at']} @ {r['ht']}" + (f" · {_tag}" if _tag else "")
    proj = f"Proj (full model): {r['at']} {r['pa']:.1f} – {r['ht']} {r['ph']:.1f}"
    model = f"Full-model line: {r['ht']} {r['ps']:+.1f} (Vegas {r['hs']:+.1f}) | Total {r['pt']:.1f} (O/U {r['ou']})"
    if r["tier_num"] == 3 and str(r.get("tr", "")).startswith("Tier 2b"):
        play = f"🎯 Lean (small stake): {r['bb']} — {r['bp']:.1f}% stress-tested · Tier 2b · edge {r['edge']:+.1f}% vs 52.4% BE"
    elif r["tier_num"] == 3:
        play = f"🎯 Official play: PASS (best lean {r['bb']} {r['bp']:.1f}% stress-tested, edge {r['edge']:+.1f}% vs 52.4% BE)"
    else:
        play = f"🎯 {r['bb']} — {r['bp']:.1f}% stress-tested win prob · Tier {r['tier_num']} · edge {r['edge']:+.1f}% vs 52.4% BE"
    for tail in (f"\n#{league} #DegenSimLab", ""):
        post = "\n".join([head, proj, model, play]) + tail
        if _x_len(post) <= 280:
            return post
    post = "\n".join([head.split(" · ")[0], proj, model.split(" | ")[0], play])
    return post if _x_len(post) <= 280 else play

def _banner_html(week_badge="", sport="NFL"):
    badge = f" · <span class='week-badge'>{week_badge}</span>" if week_badge else ""
    icon = "🏀" if sport == "NBA" else "🏈"
    return ("<div class='lab-banner'>"
            f"<div class='lab-title'>{icon} Degen Sim Lab</div>"
            f"<div class='lab-sub'>10,000-Trial Calibrated {sport} Monte Carlo Engine{badge}</div>"
            "</div>")

# ===================== v47: NBA MODE =====================
NBA_TEAMS = [
    "Atlanta", "Boston", "Brooklyn", "Charlotte", "Chicago", "Cleveland", "Dallas", "Denver", "Detroit",
    "Golden State", "Houston", "Indiana", "LA Clippers", "LA Lakers", "Memphis", "Miami", "Milwaukee",
    "Minnesota", "New Orleans", "New York", "Okla City", "Orlando", "Philadelphia", "Phoenix", "Portland",
    "Sacramento", "San Antonio", "Toronto", "Utah", "Washington"
]
NBA_DISPLAY = {"Okla City": "Oklahoma City"}
NBA_ESPN = {
    "Atlanta": "Atlanta Hawks", "Boston": "Boston Celtics", "Brooklyn": "Brooklyn Nets", "Charlotte": "Charlotte Hornets",
    "Chicago": "Chicago Bulls", "Cleveland": "Cleveland Cavaliers", "Dallas": "Dallas Mavericks", "Denver": "Denver Nuggets",
    "Detroit": "Detroit Pistons", "Golden State": "Golden State Warriors", "Houston": "Houston Rockets", "Indiana": "Indiana Pacers",
    "LA Clippers": "LA Clippers", "LA Lakers": "Los Angeles Lakers", "Memphis": "Memphis Grizzlies", "Miami": "Miami Heat",
    "Milwaukee": "Milwaukee Bucks", "Minnesota": "Minnesota Timberwolves", "New Orleans": "New Orleans Pelicans",
    "New York": "New York Knicks", "Okla City": "Oklahoma City Thunder", "Orlando": "Orlando Magic",
    "Philadelphia": "Philadelphia 76ers", "Phoenix": "Phoenix Suns", "Portland": "Portland Trail Blazers",
    "Sacramento": "Sacramento Kings", "San Antonio": "San Antonio Spurs", "Toronto": "Toronto Raptors",
    "Utah": "Utah Jazz", "Washington": "Washington Wizards"
}
NBA_ESPN_TO_TEAM = {v: k for k, v in NBA_ESPN.items()}
NBA_ABBRS = {
    "Atlanta": ["ATL"], "Boston": ["BOS"], "Brooklyn": ["BKN", "BRK"], "Charlotte": ["CHA", "CHO"], "Chicago": ["CHI"],
    "Cleveland": ["CLE"], "Dallas": ["DAL"], "Denver": ["DEN"], "Detroit": ["DET"], "Golden State": ["GS", "GSW"],
    "Houston": ["HOU"], "Indiana": ["IND"], "LA Clippers": ["LAC"], "LA Lakers": ["LAL"], "Memphis": ["MEM"], "Miami": ["MIA"],
    "Milwaukee": ["MIL"], "Minnesota": ["MIN"], "New Orleans": ["NO", "NOP"], "New York": ["NY", "NYK"], "Okla City": ["OKC"],
    "Orlando": ["ORL"], "Philadelphia": ["PHI"], "Phoenix": ["PHX", "PHO"], "Portland": ["POR"], "Sacramento": ["SAC"],
    "San Antonio": ["SA", "SAS"], "Toronto": ["TOR"], "Utah": ["UTAH", "UTA"], "Washington": ["WSH", "WAS"]
}
NBA_TR_URLS = {
    "off": "https://www.teamrankings.com/nba/stat/points-per-game",
    "def": "https://www.teamrankings.com/nba/stat/opponent-points-per-game",
    "pace": "https://www.teamrankings.com/nba/stat/possessions-per-game",
}
ET_ZONE = ZoneInfo("America/New_York")
NBA_TEAM_SD = 10.5          # per-team score SD; with the default 0.35 correlation this gives a ~12-point margin SD
NBA_L3_WEIGHT = 0.35        # weight on Last-3 (3 games is a small NBA sample, so lighter than the NFL 50%)
NBA_DEFAULT_SPREAD, NBA_DEFAULT_TOTAL = 0.0, 228.5
NBA_AVG_TOTAL = 229.0       # fallback league-average total when today's slate has no odds
NBA_OT_MEAN, NBA_OT_SD = 11.5, 4.7
NBA_NEUTRAL_INJ = "Healthy (0.0)"

NBA_REST_OPTIONS = [
    ("Neutral (0.0)", 0.0, 0.0),
    ("Away on B2B (-1.5 Away)", -1.5, 0.0),
    ("Home on B2B (-1.5 Home)", 0.0, -1.5),
    ("Both on B2B (-1.0 each)", -1.0, -1.0),
]
NBA_REST_LABELS = [x[0] for x in NBA_REST_OPTIONS]
NBA_REST_ADJ = {x[0]: (x[1], x[2]) for x in NBA_REST_OPTIONS}
NBA_SCRIPT_OPTIONS = [
    ("Normal (+0.35)", 0.35, 1.00),
    ("Shootout (+0.40, wider)", 0.40, 1.04),
    ("Grind (+0.35, tighter)", 0.35, 0.95),
    ("Blowout (+0.15)", 0.15, 1.00),
]
NBA_SCRIPT_LABELS = [x[0] for x in NBA_SCRIPT_OPTIONS]
NBA_SCRIPT_CORR = {x[0]: x[1] for x in NBA_SCRIPT_OPTIONS}
NBA_SCRIPT_SDM = {x[0]: x[2] for x in NBA_SCRIPT_OPTIONS}
NBA_INJURY_OPTIONS = [
    ("Healthy (0.0)", 0.0, 0.0, 1.00),
    ("Star Out — Priced In (0.0 | +5% SD)", 0.0, 0.0, 1.05),
    ("Star Out — Late Scratch (-3.0 Off, +1.0 Opp)", -3.0, 1.0, 1.05),
    ("Starter Out — Late (-1.5 Off, +0.5 Opp)", -1.5, 0.5, 1.00),
    ("Multiple Starters Out — Priced In (0.0 | +8% SD)", 0.0, 0.0, 1.08),
    ("Multiple Starters Out — Late (-4.0 Off, +1.5 Opp)", -4.0, 1.5, 1.08),
    ("Rotation Player Out (-0.5 Off)", -0.5, 0.0, 1.00),
    ("Defensive Anchor Out — Late (+1.5 Opp)", 0.0, 1.5, 1.00),
    ("Long-Term Out — Already in Stats (0.0)", 0.0, 0.0, 1.00),
]
NBA_INJ_LABELS = [x[0] for x in NBA_INJURY_OPTIONS]
NBA_INJ_OWN = {x[0]: x[1] for x in NBA_INJURY_OPTIONS}
NBA_INJ_OPP = {x[0]: x[2] for x in NBA_INJURY_OPTIONS}
NBA_INJ_SDM = {x[0]: x[3] for x in NBA_INJURY_OPTIONS}

# ---------- NBA data loaders (all free: ESPN + TeamRankings) ----------
@st.cache_data(ttl=21600, show_spinner=False)
def _load_nba_tr_cached():
    out = {}
    for k, u in NBA_TR_URLS.items():
        out[k] = _fetch_tr_table(u)
        if out[k] is None:
            raise RuntimeError(f"TeamRankings NBA {k} table unavailable")
    return out

def load_nba_tr():
    """Failed loads are never cached; falls back to the last good data and records a status for the warning banner."""
    empty = {k: None for k in NBA_TR_URLS}
    if _time.time() - st.session_state.get("nba_tr_fail_ts", 0.0) < 60.0:
        last = st.session_state.get("nba_tr_last_good")
        st.session_state["nba_tr_status"] = "stale" if last else "missing"
        return last or empty
    try:
        data = _load_nba_tr_cached()
        st.session_state["nba_tr_last_good"] = data
        st.session_state["nba_tr_status"] = "live"
        return data
    except Exception:
        st.session_state["nba_tr_fail_ts"] = _time.time()
        last = st.session_state.get("nba_tr_last_good")
        st.session_state["nba_tr_status"] = "stale" if last else "missing"
        return last or empty

def load_nba_slate():
    """Today's and tomorrow's NBA games (ET) with ESPN lines and final scores."""
    today = datetime.now(ET_ZONE).date()
    games, seen = [], set()
    for d in (today, today + timedelta(days=1)):
        j = _get_scoreboard(d.strftime("%Y%m%d"), "nba")
        for g in _parse_scoreboard(j, "nba")[1]["games"]:
            k = (g["away"], g["home"], g["dt"])
            if k in seen:
                continue
            seen.add(k)
            games.append(g)
    games.sort(key=lambda g: g["dt"])
    return {"label": today.strftime('%a %b %d').replace(' 0', ' '), "games": games}

def _athlete_id(ath):
    """Best-effort ESPN athlete id from an injury-feed athlete object (id, uid, $ref or profile links)."""
    for k in ("id", "athleteId"):
        v = ath.get(k)
        if v:
            return str(v)
    blob = " ".join(str(ath.get(k, "")) for k in ("uid", "$ref", "guid"))
    blob += " " + " ".join(str(l.get("href", "")) for l in (ath.get("links") or []) if isinstance(l, dict))
    m = re.search(r"(?:/athletes/|/id/|~a:)(\d+)", blob)
    return m.group(1) if m else None

def _nba_status(raw):
    s_ = str(raw).strip().lower()
    if "out" in s_:
        return "Out"
    if "doubtful" in s_:
        return "Doubtful"
    if s_ in ("day-to-day", "questionable", "probable", "game time decision", "gtd"):
        return "Questionable"
    return None

@st.cache_data(ttl=1800, show_spinner=False)
def _fetch_nba_injuries():
    """ESPN NBA injury report. Raises on any failure (or an empty feed) so a bad result is never cached."""
    url = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/injuries"
    resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
    resp.raise_for_status()
    r = resp.json()
    data = {}
    for team_obj in r.get("injuries", []):
        items = []
        for inj in team_obj.get("injuries", []):
            status = _nba_status(inj.get("status", ""))
            if status:
                ath = inj.get("athlete", {})
                items.append({"name": ath.get("shortName") or ath.get("displayName", "Unknown"),
                              "pos": (ath.get("position") or {}).get("abbreviation", ""),
                              "status": status, "id": _athlete_id(ath), "date": str(inj.get("date", "")),
                              "note": str(inj.get("shortComment") or inj.get("longComment") or "").strip()[:220]})
        data[team_obj.get("displayName", "")] = items
    if not data:
        raise ValueError("empty injury feed")
    return data

def load_nba_injuries():
    if _time.time() - st.session_state.get("_nba_inj_fail", 0.0) < 60.0:
        return {}
    try:
        return _fetch_nba_injuries()
    except Exception:
        st.session_state["_nba_inj_fail"] = _time.time()
        return {}

def _num(x):
    """Number from ESPN strings like '34.5', '2,450' or '34:12' (minutes:seconds); None if unreadable."""
    if x is None or isinstance(x, bool):
        return None
    if isinstance(x, (int, float)):
        return float(x)
    t = str(x).strip().replace(",", "")
    if not t or t in ("-", "--"):
        return None
    try:
        if ":" in t:
            mm_, ss_ = t.split(":")[:2]
            return float(mm_) + float(ss_) / 60.0
        return float(t)
    except ValueError:
        return None

def _collect_named(o, acc, depth=0):
    """Walks any JSON and collects {"name": ..., "value": ...} stat pairs (first one wins)."""
    if depth > 8:
        return
    if isinstance(o, dict):
        if isinstance(o.get("name"), str) and "value" in o:
            acc.setdefault(o["name"], o["value"])
        for v in o.values():
            _collect_named(v, acc, depth + 1)
    elif isinstance(o, list):
        for v in o:
            _collect_named(v, acc, depth + 1)

def _parse_nba_player_stats(j):
    """(games played, minutes/game, points/game) from ESPN's athlete stats JSON; None if the layout isn't recognized.
    Handles the labels + per-season stats layout and the name/value layout, with comma and MM:SS numbers."""
    if not isinstance(j, dict):
        return None
    best = None
    for cat in (j.get("categories") or []):
        if not isinstance(cat, dict):
            continue
        labels = [str(x).upper() for x in (cat.get("labels") or [])]
        if "GP" not in labels or "MIN" not in labels:
            continue
        for ent in (cat.get("statistics") or []):
            if not isinstance(ent, dict):
                continue
            season = ent.get("season") or {}
            if str(season.get("displayName", "")).lower().startswith("career"):
                continue
            stats = ent.get("stats") or []
            if len(stats) < len(labels):
                continue
            gp, mpg = _num(stats[labels.index("GP")]), _num(stats[labels.index("MIN")])
            if gp is None or mpg is None:
                continue
            ppg = _num(stats[labels.index("PTS")]) if "PTS" in labels else None
            try:
                yr = int(season.get("year"))
            except (TypeError, ValueError):
                yr = -1
            if best is None or yr >= best[0]:
                best = (yr, int(gp), mpg, ppg)
        if best:
            break
    if best:
        return {"gp": best[1], "mpg": best[2], "ppg": best[3]}
    acc = {}
    _collect_named(j, acc)
    gp, mpg, ppg = _num(acc.get("gamesPlayed")), _num(acc.get("avgMinutes")), _num(acc.get("avgPoints"))
    if gp is not None and mpg is not None:
        return {"gp": int(gp), "mpg": mpg, "ppg": ppg}
    return None

def _parse_nba_leaders(j):
    """Rows from ESPN's season leaderboard (one call, every player): id, names, team, games played, minutes, points."""
    if not isinstance(j, dict):
        return []
    names_by_cat = {}
    for c in (j.get("categories") or []):
        if isinstance(c, dict):
            names_by_cat[c.get("name")] = [str(n) for n in (c.get("names") or [])]
    rows = []
    for row in (j.get("athletes") or []):
        if not isinstance(row, dict):
            continue
        ath = row.get("athlete") or {}
        vals = {}
        for c in (row.get("categories") or []):
            if not isinstance(c, dict):
                continue
            arr = c.get("values") or c.get("totals") or c.get("stats") or []
            for k, v in zip(names_by_cat.get(c.get("name"), []), arr):
                vals.setdefault(k, v)
        mpg = _num(vals.get("avgMinutes"))
        if mpg is None:
            continue
        gp = _num(vals.get("gamesPlayed"))
        rows.append({"id": str(ath.get("id", "")), "display": str(ath.get("displayName", "")), "short": str(ath.get("shortName", "")),
                     "team": str(ath.get("teamShortName") or ath.get("teamAbbreviation") or "").upper(),
                     "gp": int(gp) if gp is not None else None, "mpg": mpg, "ppg": _num(vals.get("avgPoints"))})
    return rows

@st.cache_data(ttl=21600, show_spinner=False)
def _fetch_nba_leaders():
    url = "https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/statistics/byathlete"
    params = {"region": "us", "lang": "en", "contentorigin": "espn", "isqualified": "false", "page": "1", "limit": "1000"}
    resp = requests.get(url, params=params, headers={"User-Agent": "Mozilla/5.0"}, timeout=12)
    resp.raise_for_status()
    rows = _parse_nba_leaders(resp.json())
    if not rows:
        raise ValueError("leaderboard layout not recognized")
    return rows

def nba_leaders():
    """Fail-soft wrapper: [] on failure, remembered for 5 minutes, with the reason kept for the injury card."""
    f = st.session_state.get("_nba_lead_fail")
    if f and _time.time() - f[0] < 300.0:
        return []
    try:
        return _fetch_nba_leaders()
    except Exception as ex:
        reason = f"leaderboard {type(ex).__name__}: {str(ex)[:60]}"
        st.session_state["_nba_lead_fail"] = (_time.time(), reason)
        st.session_state["_nba_stat_err"] = reason
        return []

def _name_key(s):
    """(first initial, last name) from any name form, ignoring accents, punctuation and suffixes."""
    import unicodedata
    t = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    toks = _norm_name(t).split()
    return (toks[0][0], toks[-1]) if toks else None

def _match_leader(rows, name, team_short):
    """Matches an injury-feed player (e.g. 'Y. Hansen') to a leaderboard row by name and team."""
    key = _name_key(name)
    if not key or not rows:
        return None
    abbrs = {a.upper() for a in NBA_ABBRS.get(team_short, [])}
    cands = [r for r in rows if key in (_name_key(r["short"]), _name_key(r["display"]))]
    on_team = [r for r in cands if r["team"] in abbrs] if abbrs else []
    pool = on_team or (cands if len(cands) == 1 else [])
    if len(pool) > 1:
        exact = [r for r in pool if _norm_name(r["short"]) == _norm_name(name) or _norm_name(r["display"]) == _norm_name(name)]
        pool = exact if len(exact) == 1 else []
    if len(pool) != 1:
        return None
    r = pool[0]
    return {"gp": r["gp"] if r["gp"] is not None else 0, "mpg": r["mpg"], "ppg": r["ppg"]}

@st.cache_data(ttl=21600, show_spinner=False)
def _fetch_nba_player(athlete_id):
    url = f"https://site.web.api.espn.com/apis/common/v3/sports/basketball/nba/athletes/{athlete_id}/stats"
    resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=6)
    if resp.status_code == 404:
        return {"gp": 0, "mpg": 0.0, "ppg": 0.0}   # v56: no stats page = no games played this season (treated as long-term / depth)
    resp.raise_for_status()
    prof = _parse_nba_player_stats(resp.json())
    if prof is None:
        raise ValueError("stats layout not recognized")
    return prof

def nba_player_profile(name, team_short, athlete_id=None):
    """Minutes/points for one player: season leaderboard by name + team first, then the per-athlete endpoint if an id exists."""
    prof = _match_leader(nba_leaders(), name, team_short)
    if prof:
        return prof
    if not athlete_id:
        if not st.session_state.get("_nba_lead_fail"):
            st.session_state["_nba_stat_err"] = f"{name} not found in the minutes leaderboard and the injury feed gave no player id"
        return None
    aid = str(athlete_id)
    fails = st.session_state.setdefault("_nba_stat_fails", {})
    f = fails.get(aid)
    if f and _time.time() - f[0] < 600.0:
        return None
    if st.session_state.get("_nba_stat_streak", 0) >= 6 and _time.time() - st.session_state.get("_nba_stat_break", 0.0) < 300.0:
        return None
    try:
        prof = _fetch_nba_player(aid)
        st.session_state["_nba_stat_streak"] = 0
        return prof
    except Exception as ex:
        reason = f"{type(ex).__name__}: {str(ex)[:70]}"
        fails[aid] = (_time.time(), reason)
        st.session_state["_nba_stat_err"] = reason
        st.session_state["_nba_stat_streak"] = st.session_state.get("_nba_stat_streak", 0) + 1
        if st.session_state["_nba_stat_streak"] >= 6:
            st.session_state["_nba_stat_break"] = _time.time()
        return None

def nba_role(mpg, ppg):
    if mpg is None:
        return None
    if ppg is not None and ppg >= 22.0:
        return "star"
    if mpg >= 26.0:
        return "starter"
    return "rotation" if mpg >= 14.0 else "depth"

def _age_hours(date_str):
    try:
        dt = datetime.fromisoformat(str(date_str).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=ZoneInfo("UTC"))
        return (datetime.now(ZoneInfo("UTC")) - dt).total_seconds() / 3600.0
    except Exception:
        return None

def _is_fresh(date_str, hours=30):
    a = _age_hours(date_str)
    return a is not None and a <= hours

def _age_txt(age):
    if age is None:
        return "report time unknown"
    return "reported under 1h ago" if age < 1 else f"reported {age:.0f}h ago"

_LONG_NOTE = re.compile(r"season|indefinite|surgery|weeks|months|extended|rehab|recover|torn|rupture|fractur|expected to miss|return", re.I)
NBA_BREAKING_HOURS = 3.0
NBA_LONG_REPORT_HOURS = 720.0   # v66: an Out report 30+ days old is a long-term absence already in the stats
_TRADE_NOTE = re.compile(r"trade[- ]pending|pending trade|not injury[- ]related|newly acquired|acquired (?:in|via) (?:a )?trade", re.I)

@st.cache_resource
def _nba_first_seen_store():
    """v57: lives in the server process, so first-seen injury times survive browser refreshes (not an app restart)."""
    return {}

def _nba_effective_date(team_short, q):
    """v56: ESPN resets an injury's date when a player is re-listed with the same status and note. Remember the FIRST date seen this session
    for that (team, player, status, note) and keep using it, so an afternoon re-listing is not re-tagged BREAKING."""
    seen = _nba_first_seen_store()
    key = (str(team_short), str(q.get("name")), str(q.get("status")), re.sub(r"\W+", " ", str(q.get("note", ""))).strip().lower()[:80])
    cur, prev = q.get("date"), seen.get(key)
    a_cur = _age_hours(cur)
    if prev is None:
        seen[key] = cur
        return cur, False
    a_prev = _age_hours(prev)
    if a_prev is not None and (a_cur is None or a_prev > a_cur + 0.05):
        return prev, True
    seen[key] = cur
    return cur, False

def nba_annotate(plist, team_gp=None, team_short=None):
    """Adds role (minutes/points), report age and availability. 'breaking' = report under 3 hours old and not a long-term note."""
    out = []
    for p in plist:
        q = dict(p)
        q["avail"], q["role"] = "n/a", None
        if q["status"] in ("Out", "Doubtful"):
            eff_date, relisted = _nba_effective_date(team_short, q)
            age = _age_hours(eff_date)
            q["relisted"] = relisted
            q["age"] = age
            q["fresh"] = age is not None and age <= 30.0
            long_note = bool(_LONG_NOTE.search(str(q.get("note", ""))))
            q["breaking"] = age is not None and age <= NBA_BREAKING_HOURS and not long_note
            if _TRADE_NOTE.search(str(q.get("note", ""))):
                q["trade"], q["avail"], q["breaking"] = True, "trade", False     # v64: new arrival who can't play yet — not an injury, no stats for this team
                out.append(q)
                continue
            prof = nba_player_profile(q.get("name"), team_short, q.get("id"))
            if prof is None:
                q["avail"] = "unknown"
            else:
                q.update({"gp": prof["gp"], "mpg": prof["mpg"], "ppg": prof["ppg"]})
                q["role"] = nba_role(prof["mpg"], prof["ppg"])
                if q["role"] == "depth":
                    q["breaking"] = False        # v57: depth players can't change any preset, so no BREAKING tag
                if prof["gp"] == 0:
                    q["avail"] = "long"
                elif team_gp:
                    q["missed"] = max(0, int(team_gp) - prof["gp"])
                    big = q["missed"] >= max(8, 0.4 * team_gp)
                    q["avail"] = "long" if (big and (long_note or not q["fresh"])) else "active"
                else:
                    q["avail"] = "active"
        if q["status"] == "Out" and q.get("age") is not None and q["age"] >= NBA_LONG_REPORT_HOURS and q.get("avail") != "long":
            q["avail"], q["breaking"], q["long_by_age"] = "long", False, True      # v66
        out.append(q)
    return out

def nba_suggest_preset(plist):
    trd = [p for p in plist if p.get("trade")]
    outs = [p for p in plist if p["status"] in ("Out", "Doubtful") and not p.get("trade")]
    trd_msg = (f"{', '.join(p['name'] for p in trd[:4])} listed as trade pending — not an injury; the roster changed, so season ratings are stale.") if trd else ""
    if not outs and trd:
        return NBA_NEUTRAL_INJ, trd_msg
    if not outs:
        qn = [p for p in plist if p["status"] == "Questionable"]
        return NBA_NEUTRAL_INJ, (f"{len(qn)} day-to-day / questionable — monitor pregame." if qn else "No key players ruled out.")
    live, notes = [], ([trd_msg.rstrip(".")] if trd_msg else [])
    for p in outs:
        if p.get("avail") == "long":
            notes.append(f"{p['name']} out long-term (already in stats)")
        elif p.get("role") == "depth":
            notes.append(f"{p['name']} plays few minutes (negligible)")
        else:
            live.append(p)
    stars = [p for p in live if p.get("role") == "star"]
    starters = [p for p in live if p.get("role") == "starter"]
    unknown = [p for p in live if p.get("role") is None]
    key_ps = stars + starters
    brk = [p for p in key_ps if p.get("breaking")]
    ages = [p["age"] for p in key_ps if p.get("age") is not None]
    rep = _age_txt(min(ages) if ages else None)
    names = lambda ps: ", ".join(f"{p['name']} ({p.get('mpg', 0):.0f} mpg)" for p in ps[:3])
    tail = (" Also: " + "; ".join(notes[:3]) + ".") if notes else ""
    rots = [p for p in live if p.get("role") == "rotation"]
    if rots and key_ps:
        tail += f" Rotation also out: {names(rots)}."
    if brk:
        bstars = [p for p in brk if p.get("role") == "star"]
        if len(brk) >= 2:
            return NBA_INJ_LABELS[5], f"{names(brk)} newly ruled out ({_age_txt(min(p['age'] for p in brk))}) — use only if the line hasn't moved yet.{tail}"
        if bstars:
            return NBA_INJ_LABELS[2], f"Star {names(brk)} newly ruled out ({_age_txt(brk[0]['age'])}) — use only if the line hasn't moved yet.{tail}"
        return NBA_INJ_LABELS[3], f"Starter {names(brk)} newly ruled out ({_age_txt(brk[0]['age'])}) — use only if the line hasn't moved yet.{tail}"
    if rots and not key_ps:
        rbrk = [p for p in rots if p.get("breaking")]
        if rbrk:
            return NBA_INJ_LABELS[6], f"Rotation {names(rbrk)} newly ruled out ({_age_txt(min(p['age'] for p in rbrk))}) — small impact; use only if the line hasn't moved yet.{tail}"
        r_ages = [p["age"] for p in rots if p.get("age") is not None]
        return NBA_NEUTRAL_INJ, f"Rotation {names(rots)} out; {_age_txt(min(r_ages) if r_ages else None)} — the line already reflects it.{tail}"
    if len(key_ps) >= 2:
        return NBA_INJ_LABELS[4], f"{names(key_ps)} out; {rep} — the line already reflects it, so variance only.{tail}"
    if stars:
        return NBA_INJ_LABELS[1], f"Star {names(stars)} out; {rep} — the line already reflects it, so variance only.{tail}"
    if starters:
        return NBA_NEUTRAL_INJ, f"Starter {names(starters)} out; {rep} — the line already reflects it.{tail}"
    if unknown:
        return NBA_NEUTRAL_INJ, (f"{', '.join(p['name'] for p in unknown[:3])} out, but minutes data couldn't be matched — "
                                 f"pick a preset only if he is a top player and it isn't priced in.{tail}")
    if any(p.get("avail") == "long" for p in outs) and not any(p.get("role") not in (None, "depth") and p.get("avail") != "long" for p in outs):
        return NBA_INJ_LABELS[8], "Absences are long-term and already in season / Last-3 stats." + tail
    return NBA_NEUTRAL_INJ, "Out players are low-minute depth — negligible." + tail

def nba_render_injury_box(team_short, plist, sel_key):
    rec_preset, rec_reason = nba_suggest_preset(plist)
    if not plist:
        body = "Clean — no injuries listed."
    else:
        rows = []
        for p in plist[:6]:
            cls = "badge-out" if p["status"] in ("Out", "Doubtful") else "badge-q"
            tag = {"Out": "OUT", "Doubtful": "DBT"}.get(p["status"], "Q")
            extra = ""
            if p.get("role") and p.get("mpg") is not None:
                bits = [p["role"], f"{p['mpg']:.0f} mpg"]
                if p.get("age") is not None:
                    bits.append("under 1h ago" if p["age"] < 1 else f"{p['age']:.0f}h ago")
                if p.get("avail") == "long":
                    bits.append("long-term")
                extra = " (" + ", ".join(bits) + ")"
            if p.get("trade"):
                extra = " (trade pending — not an injury)"
            rows.append(f"<span class='{cls}'>[{tag}]</span> {p['pos']} {p['name']}{extra}")
        more = f" (+{len(plist) - 6} more)" if len(plist) > 6 else ""
        body = " · ".join(rows) + more
    st.markdown(
        f"<div class='live-card'><div class='live-card-hdr'>🏥 {NBA_DISPLAY.get(team_short, team_short)} Injury Report</div>"
        f"<div class='live-body'>{body}</div>"
        f"<span class='live-pick'>💡 Suggested (optional): {rec_preset}</span> <span class='live-body'>— {rec_reason}</span></div>",
        unsafe_allow_html=True
    )
    if st.session_state.get(sel_key, NBA_NEUTRAL_INJ) != rec_preset:
        st.button("✅ Use recommendation (optional)", key=f"use_rec_{sel_key}", on_click=_apply_injury_rec,
                  args=(sel_key, rec_preset), use_container_width=True)
    if any(p.get("avail") == "unknown" for p in plist):
        _why = st.session_state.get("_nba_stat_err", "no data returned")
        st.caption(f"Couldn't verify a player's minutes ({_why}) — leave Healthy (0.0) unless he is a top player and it isn't already in the line.")

# ---------- NBA rest + script recommendations ----------
def nba_rest_rec(away, home, game_dt):
    """v56: a standard back-to-back is suggested as Neutral (markets price it). -1.5 is suggested only when the tired team is also playing its
    3rd game in 4 nights. A manual matchup (no game time) is checked against today's schedule but never suggests a deduction."""
    manual = game_dt is None
    base = (game_dt.astimezone(ET_ZONE).date() if game_dt else datetime.now(ET_ZONE).date())

    def _played(days_back):
        j = _get_scoreboard((base - timedelta(days=days_back)).strftime("%Y%m%d"), "nba")
        if not j:
            return None
        out = set()
        for g in _parse_scoreboard(j, "nba")[1]["games"]:
            out.add(g["away"])
            out.add(g["home"])
        return out

    played = _played(1)
    if played is None:
        return NBA_REST_LABELS[0], "Couldn't check yesterday's games — verify rest and travel pregame."
    a_b2b, h_b2b = away in played, home in played
    if manual:
        who = " and ".join(NBA_DISPLAY.get(x, x) for x, f in ((away, a_b2b), (home, h_b2b)) if f)
        note = f"{who} played yesterday per today's schedule — " if who else "Neither team played yesterday per today's schedule — "
        return NBA_REST_LABELS[0], "Manual matchup (not on the active slate): " + note + "verify the game date and rest pregame. Markets already price back-to-backs."
    if a_b2b and h_b2b:
        return NBA_REST_LABELS[0], "Both teams played yesterday, so rest roughly cancels. Markets already price back-to-backs."
    if not a_b2b and not h_b2b:
        return NBA_REST_LABELS[0], "Neither team played yesterday — standard rest."
    tired, is_away = (away, True) if a_b2b else (home, False)
    p2, p3 = _played(2), _played(3)
    stacked = bool((p2 and tired in p2) or (p3 and tired in p3))
    nm = NBA_DISPLAY.get(tired, tired)
    if stacked:
        return (NBA_REST_LABELS[1] if is_away else NBA_REST_LABELS[2],
                f"{nm} played yesterday and also earlier in the last 3 days (3rd game in 4 nights). Markets price a normal back-to-back, but stacked fatigue may be under-priced — the -1.5 is optional.")
    return NBA_REST_LABELS[0], f"{nm} played yesterday (second night of a back-to-back) — markets already price this; leave Neutral unless there is unpriced travel or overtime."

def nba_script_rec(h_sprd, ou_tot, pace_d, avg_total):
    """Returns (script label, reason). Slow games tighten both teams' scoring; blowouts lower the teams' correlation."""
    abs_s = abs(h_sprd)
    if abs_s >= 11.0:
        return NBA_SCRIPT_LABELS[3], f"Wide spread ({abs_s:.1f}) — starters may sit late and bench units play unpredictably, which lowers the teams' scoring correlation."
    if ou_tot >= avg_total + 6.0 and pace_d >= 0.5:
        return NBA_SCRIPT_LABELS[1], f"High total ({ou_tot}) and fast pace ({pace_d:+.1f} poss) — more possessions, so scoring swings are wider."
    if ou_tot <= avg_total - 6.0 and pace_d <= -0.5:
        return NBA_SCRIPT_LABELS[2], f"Low total ({ou_tot}) and slow pace ({pace_d:+.1f} poss) — fewer possessions, so both teams' scoring swings are smaller."
    return NBA_SCRIPT_LABELS[0], f"Balanced line ({abs_s:.1f} sprd / {ou_tot} O/U) — standard correlation."

# ---------- NBA model ----------
def get_metrics_nba(tr, away, home, ou_tot, ref_total=NBA_AVG_TOTAL):
    """Returns (ok, away_pwr, home_pwr, away_sd, home_sd, pace_delta). Power = TeamRankings season / venue / Last-3 blend.
    Score SD scales with the square root of the total (variance grows with possessions) relative to the league-average total."""
    sd = round(float(NBA_TEAM_SD * np.clip(np.sqrt(ou_tot / max(ref_total, 1.0)), 0.93, 1.07)), 1)
    ap = hp = None
    pdlt = 0.0
    w3 = NBA_L3_WEIGHT
    try:
        if tr.get("off") is not None and tr.get("def") is not None:
            o, d = tr["off"], tr["def"]
            if all(t in o.index and t in d.index for t in (away, home)):
                blend = lambda t, team, col: (1 - w3) * (0.75 * t.loc[team, "S"] + 0.25 * t.loc[team, col]) + w3 * t.loc[team, "L3"]
                a_off, h_def = blend(o, away, "A"), blend(d, home, "H")
                h_off, a_def = blend(o, home, "H"), blend(d, away, "A")
                ap_, hp_ = (a_off + h_def) / 2.0, (h_off + a_def) / 2.0
                if np.isfinite(ap_) and np.isfinite(hp_):
                    ap, hp = float(ap_), float(hp_)
        if tr.get("pace") is not None and away in tr["pace"].index and home in tr["pace"].index:
            p = tr["pace"]
            a_pace = (1 - w3) * p.loc[away, "S"] + w3 * p.loc[away, "L3"]
            h_pace = (1 - w3) * p.loc[home, "S"] + w3 * p.loc[home, "L3"]
            val = ((a_pace + h_pace) / 2.0) - p["S"].mean()
            pdlt = round(float(val), 2) if np.isfinite(val) else 0.0
    except Exception:
        ap = hp = None
    ok = ap is not None
    return ok, (round(ap, 1) if ok else None), (round(hp, 1) if ok else None), sd, sd, pdlt

def run_nba_sim(am, hm, a_sd, h_sd, corr, z1, z2, rng, n_sims):
    """Regulation + overtime scores from shared random draws (used for the model run and the market-only baseline)."""
    z_away = corr * z1 + np.sqrt(max(0.0, 1.0 - corr ** 2)) * z2
    sa = np.maximum(70.0, np.rint(am + a_sd * z_away))
    sh = np.maximum(70.0, np.rint(hm + h_sd * z1))
    for _ in range(4):
        ties = sa == sh
        k = int(np.sum(ties))
        if k == 0:
            break
        oa = np.maximum(0.0, np.rint(rng.normal(NBA_OT_MEAN, NBA_OT_SD, k)))
        oh = np.maximum(0.0, np.rint(rng.normal(NBA_OT_MEAN + 0.3, NBA_OT_SD, k)))
        sa[ties] += oa
        sh[ties] += oh
    ties = sa == sh
    k = int(np.sum(ties))
    if k:
        sh[ties] += np.where(rng.random(k) < 0.5, 1.0, 0.0)
        sa[ties] += np.where(sh[ties] == sa[ties], 1.0, 0.0)
    return sa, sh

def nba_simulate(away_t, home_t, h_sprd, ou_tot, a_pwr, h_pwr, a_sd, h_sd, script_lbl, rest_lbl, a_inj, h_inj, rng=None, n_sims=10000, ctx=None, pwr_w=POWER_BASE_W, started=False, fresh_inj=False):
    """Full NBA run: model + market-only baseline on the same draws; returns the result dict the cards and GameLog use."""
    rng = rng if rng is not None else np.random.default_rng()
    a_sprd = 0.0 - h_sprd
    a_veg = (ou_tot / 2.0) - (a_sprd / 2.0)
    h_veg = (ou_tot / 2.0) - (h_sprd / 2.0)
    if a_pwr is None or h_pwr is None:
        a_pwr, h_pwr = a_veg, h_veg
    rest_a, rest_h = NBA_REST_ADJ[rest_lbl]
    rm_a = (rest_a - rest_h) / 2.0                     # v58: rest shifts the MARGIN only (split so the combined total is unchanged)
    rm_h = -rm_a
    a_net, h_net = _split_total_effect(NBA_INJ_OWN[a_inj] + NBA_INJ_OPP[h_inj], NBA_INJ_OWN[h_inj] + NBA_INJ_OPP[a_inj], NBA_INJ_TOTAL_PASS)
    corr, sdm = NBA_SCRIPT_CORR[script_lbl], NBA_SCRIPT_SDM[script_lbl]
    a_sd_b, h_sd_b = a_sd * sdm, h_sd * sdm            # script is a shape choice, so the market-only baseline uses it too
    a_sd_eff, h_sd_eff = a_sd_b * NBA_INJ_SDM[a_inj], h_sd_b * NBA_INJ_SDM[h_inj]
    vw = 1.0 - float(pwr_w)                            # v57: market weight; the power weight is reduced when key players are out
    am = max(80.0, vw * a_veg + (1 - vw) * a_pwr + rm_a + a_net)
    hm = max(80.0, vw * h_veg + (1 - vw) * h_pwr + rm_h + h_net)
    k_inj = NBA_STRESS_KEEP_FRESH if fresh_inj else NBA_STRESS_KEEP           # v64: fresh star/starter news gets a lighter haircut than a guessed preset
    am_s = max(80.0, vw * a_veg + (1 - vw) * a_pwr + 0.5 * rm_a + k_inj * a_net)      # stress test: rest card halved, injury presets cut
    hm_s = max(80.0, vw * h_veg + (1 - vw) * h_pwr + 0.5 * rm_h + k_inj * h_net)
    _adj_on = abs(rm_a) > 0 or (abs(a_net) + abs(h_net)) > 0
    z1, z2 = rng.standard_normal(n_sims), rng.standard_normal(n_sims)
    sa, sh = run_nba_sim(am, hm, a_sd_eff, h_sd_eff, corr, z1, z2, rng, n_sims)
    if _adj_on:
        sa_s, sh_s = run_nba_sim(am_s, hm_s, a_sd_eff, h_sd_eff, corr, z1, z2, rng, n_sims)
    sa_n, sh_n = run_nba_sim(a_veg, h_veg, a_sd_b, h_sd_b, corr, z1, z2, rng, n_sims)
    base_ac, base_ov = cover_over_pcts(sa_n, sh_n, h_sprd, ou_tot)
    shift_ats = float(np.clip(base_ac - 50.0, -8.0, 8.0))
    shift_tot = float(np.clip(base_ov - 50.0, -8.0, 8.0))
    away_win = float(np.mean(sa > sh) * 100.0)
    home_win = float(np.mean(sh > sa) * 100.0)
    raw_ac, raw_ov = cover_over_pcts(sa, sh, h_sprd, ou_tot)
    a_cov = float(np.clip(raw_ac - shift_ats, 0.0, 100.0))
    ov_p = float(np.clip(raw_ov - shift_tot, 0.0, 100.0))
    h_cov, un_p = 100.0 - a_cov, 100.0 - ov_p
    if _adj_on:
        raw_ac_s, raw_ov_s = cover_over_pcts(sa_s, sh_s, h_sprd, ou_tot)
        ac_s = float(np.clip(raw_ac_s - shift_ats, 0.0, 100.0))
        ov_s = float(np.clip(raw_ov_s - shift_tot, 0.0, 100.0))
    else:
        ac_s, ov_s = a_cov, ov_p                        # v64: nothing hand-set to stress, so copy the full model (no overtime-draw noise)
    pa, ph = float(np.mean(sa)), float(np.mean(sh))
    bets_s = [ac_s, 100.0 - ac_s, ov_s, 100.0 - ov_s]
    bets = {f"{NBA_DISPLAY.get(away_t, away_t)} {a_sprd:+.1f}": a_cov, f"{NBA_DISPLAY.get(home_t, home_t)} {h_sprd:+.1f}": h_cov,
            f"Over {ou_tot}": ov_p, f"Under {ou_tot}": un_p}
    _eff = {k: min(v_, bets_s[i_]) for i_, (k, v_) in enumerate(bets.items())}     # v62: stress-tested probability per bet
    bb = max(_eff, key=_eff.get)
    bp = _eff[bb]
    bp_full = bets[bb]
    bp_half = bets_s[list(bets.keys()).index(bb)]
    edge = bp - 52.4
    half_names = (["rest card"] if abs(rm_a) > 0 else []) + (["injury presets" + (" (only 25% cut: fresh news)" if fresh_inj else "")] if (abs(a_net) + abs(h_net)) > 0 else [])
    tier, tr_lbl, why = _gate_tier(bp_full, bp_half, started, half_names)

    r = {"at": away_t, "ht": home_t, "as": a_sprd, "hs": h_sprd, "ou": ou_tot,
         "pa": pa, "ph": ph, "ps": pa - ph, "pt": pa + ph,
         "aw": away_win, "hw": home_win, "aml": prob_to_american(away_win), "hml": prob_to_american(home_win),
         "ac": a_cov, "hc": h_cov, "ov": ov_p, "un": un_p,
         "bb": bb, "bp": bp, "edge": edge, "tier_num": tier, "tr": tr_lbl, "why": why,
         "shift_tot": shift_tot, "shift_ats": shift_ats, "week": "",
         "bp_half": bp_half, "bp_full": bp_full, "started": bool(started), "tier_raw": _tier_of(bp_full), "half_names": half_names,
         "ac_h": ac_s, "hc_h": 100.0 - ac_s, "ov_h": ov_s, "un_h": 100.0 - ov_s,
         "pwr_w": float(pwr_w),
         "pwr_shift_h": float(pwr_w) * ((h_pwr - h_veg) - (a_pwr - a_veg)),
         "adj_shift_h": float((rest_h + h_net) - (rest_a + a_net))}
    r.update(ctx or {})
    return r

# ---------- NBA line / reset callbacks ----------
def _nba_set_lines(away, home):
    g = st.session_state.get("_nba_slate_games", {}).get(f"{away}@{home}")
    hs = g.get("home_spread") if g else None
    tt = g.get("total") if g else None
    spr = float(hs) if hs is not None else NBA_DEFAULT_SPREAD
    tot = float(tt) if tt is not None else NBA_DEFAULT_TOTAL
    st.session_state["nba_spr_in"], st.session_state["nba_tot_in"] = spr, tot
    both = hs is not None and tt is not None
    st.session_state["nba_line_src"] = "espn" if both else "manual"
    st.session_state["_nba_line_loaded"] = (spr, tot) if both else None

def _nba_reset_for_matchup(away, home):
    st.session_state["nba_res"] = None
    st.session_state["nba_rest_sel"] = NBA_REST_LABELS[0]
    st.session_state["nba_corr_sel"] = NBA_SCRIPT_LABELS[0]
    st.session_state["nba_a_inj_sel"] = NBA_NEUTRAL_INJ
    st.session_state["nba_h_inj_sel"] = NBA_NEUTRAL_INJ
    _nba_set_lines(away, home)

def _nba_on_team_change():
    a, h = st.session_state.get("nba_away_sel"), st.session_state.get("nba_home_sel")
    st.session_state["nba_slate_sel"] = None
    if a and h and a != h:
        _nba_reset_for_matchup(a, h)
    else:
        st.session_state["nba_res"] = None

def _nba_on_slate_change():
    g = st.session_state.get("_nba_slate_games", {}).get(st.session_state.get("nba_slate_sel"))
    if not g:
        return
    st.session_state["nba_away_sel"], st.session_state["nba_home_sel"] = g["away"], g["home"]
    _nba_reset_for_matchup(g["away"], g["home"])

def _nba_reset_all():
    for k, v in (("nba_res", None), ("nba_away_sel", None), ("nba_home_sel", None), ("nba_slate_sel", None),
                 ("nba_rest_sel", NBA_REST_LABELS[0]), ("nba_corr_sel", NBA_SCRIPT_LABELS[0]),
                 ("nba_a_inj_sel", NBA_NEUTRAL_INJ), ("nba_h_inj_sel", NBA_NEUTRAL_INJ),
                 ("nba_spr_in", NBA_DEFAULT_SPREAD), ("nba_tot_in", NBA_DEFAULT_TOTAL),
                 ("nba_line_src", "manual"), ("_nba_line_loaded", None)):
        st.session_state[k] = v

# ---------- NBA GameLog tab ----------
def _nba_log_csv_drawer(log_key, open_key, fname):
    if not st.session_state.get(open_key):
        if st.button("📋 Copy / Export GameLog CSV", use_container_width=True, key=f"{open_key}_btn"):
            st.session_state[open_key] = True
            st.rerun()
        return
    _csv_text = st.session_state[log_key].to_csv(index=False)
    if st.button("✕ Close", use_container_width=True, key=f"{open_key}_close_top"):
        st.session_state[open_key] = False
        st.rerun()
    st.caption(f"Tap the copy icon on the box (or press and hold to select all), then paste into Notes or Files and save as {fname}. "
               "You can restore it later with the 📥 uploader below.")
    st.code(_csv_text, language="text")
    st.download_button("⬇️ Download as a file (iPhone may open a file preview)", _csv_text.encode("utf-8"),
                       fname, "text/csv", use_container_width=True, key=f"{open_key}_dl")
    if st.button("✕ Close", use_container_width=True, key=f"{open_key}_close_bottom"):
        st.session_state[open_key] = False
        st.rerun()

def render_nba_log_tab():
    LK = "nba_gamelog"
    st.markdown(LOG_CSS, unsafe_allow_html=True)
    st.markdown(
        "<div class='lab-banner'><div class='lab-title'>📒 NBA GameLog</div>"
        "<div class='lab-sub'>Pre-game sim projections · tiered bets · post-game HIT / MISS grading</div></div>",
        unsafe_allow_html=True
    )
    log_df = st.session_state[LK]
    if len(log_df) == 0:
        st.info("No NBA games logged yet. Run a simulation and tap **📝 Log Game**.")
    else:
        gdf = log_df[log_df["Status"] == "Graded"]
        s1, s2, s3 = st.columns(3)
        s1.metric("Logged", len(log_df))
        s2.metric("Graded", len(gdf))
        ml_h = int((gdf["ML Result"] == "HIT").sum()); ml_m = int((gdf["ML Result"] == "MISS").sum())
        s3.metric("ML Record", f"{ml_h}-{ml_m}")
        tcols = st.columns(3)
        for t, col in zip((1, 2, 3), tcols):
            h, m, p = _tier_record(gdf, t) if len(gdf) else (0, 0, 0)
            rate = f"{h / (h + m) * 100:.0f}%" if (h + m) else "—"
            col.markdown(
                f"<div class='sum-card sum-t{t}'><div class='sum-lbl'>Tier {t}</div>"
                f"<div class='sum-big'>{h}-{m}{('-' + str(p)) if p else ''}</div>"
                f"<div class='sum-sub'>Hit rate {rate}</div></div>",
                unsafe_allow_html=True
            )
        _ag = st.session_state.pop("_nba_ag_msg", None)
        if _ag:
            getattr(st, _ag[0])(_ag[1])
        if int((log_df["Status"] == "Pending").sum()) > 0:
            if st.button("🔄 Auto-Grade Completed Games", use_container_width=True, type="primary", key="nba_autograde"):
                n_done, n_left, reached = auto_grade_pending(LK, "nba")
                if not reached:
                    st.session_state["_nba_ag_msg"] = ("warning", "Couldn't reach ESPN scores right now. Try again in a minute, or grade manually below.")
                elif n_done:
                    st.session_state["_nba_ag_msg"] = ("success", f"Graded {n_done} game{'s' if n_done != 1 else ''}." + (f" {n_left} not final yet." if n_left else ""))
                else:
                    st.session_state["_nba_ag_msg"] = ("info", f"No finished games found yet — {n_left} still pending.")
                st.rerun()
        with st.expander("🏁 Grade a Game (enter final score)", expanded=len(log_df[log_df["Status"] == "Pending"]) > 0):
            ids = list(log_df["ID"])
            lbl = {rw["ID"]: f"{rw['Game Date']} · {rw['Matchup']} ({rw['Status']})" for _, rw in log_df.iterrows()}
            pend = [i for i in ids if lbl[i].endswith("(Pending)")]
            order = pend + [i for i in ids if i not in pend]
            sel = select_only(st, "Game", order, format_func=lambda x: lbl[x], key="nba_grade_sel")
            sel_row = log_df[log_df["ID"] == sel].iloc[0]
            g1, g2 = st.columns(2)
            fa = g1.number_input(f"{sel_row['Away']} Final", min_value=0, step=1, value=0, key=f"nba_fa_{sel}")
            fh = g2.number_input(f"{sel_row['Home']} Final", min_value=0, step=1, value=0, key=f"nba_fh_{sel}")
            gb1, gb2 = st.columns(2)
            if gb1.button("✅ Grade Game", use_container_width=True, type="primary", key="nba_grade_btn"):
                ml_r, sp_r, tt_r = grade_log_row(sel_row, int(fa), int(fh))
                ix = st.session_state[LK].index[st.session_state[LK]["ID"] == sel][0]
                st.session_state[LK].loc[ix, ["Final Away", "Final Home", "ML Result", "Spread Result", "Total Result", "Status"]] = [
                    int(fa), int(fh), ml_r, sp_r, tt_r, "Graded"
                ]
                st.rerun()
            if gb2.button("🗑️ Remove Game", use_container_width=True, key="nba_remove_btn"):
                st.session_state[LK] = st.session_state[LK][st.session_state[LK]["ID"] != sel].reset_index(drop=True)
                st.rerun()
        _log_persist_note()
        render_clv_box(LK, "nba")
        render_calibration_box(LK)
        view = st.radio("Show", ["All", "Pending", "Graded"], horizontal=True, label_visibility="collapsed", key="nba_log_view")
        show = log_df.copy()
        if view != "All":
            show = show[show["Status"] == view]
        show = show.sort_values(["Game Date", "Logged At"], ascending=False)
        if len(show) == 0:
            st.caption("Nothing here yet.")
        for _, rw in show.iterrows():
            render_log_card(rw, "rest")
        _nba_log_csv_drawer(LK, "_nba_csv_open", "nba_gamelog.csv")
    with st.expander("📥 Restore a saved NBA GameLog CSV"):
        up = st.file_uploader("Upload nba_gamelog.csv", type="csv", key="nba_log_upload")
        if up is not None and st.button("Load Uploaded Log", use_container_width=True, key="nba_load_btn"):
            try:
                up_df = pd.read_csv(up)
                for c in LOG_COLS:
                    if c not in up_df.columns:
                        up_df[c] = None
                up_df = up_df[LOG_COLS].fillna({"ML Result": "", "Spread Result": "", "Total Result": "", "Week": "",
                                                 "Wind Setting": "", "Script Setting": "", "Away Injury": "", "Home Injury": "", "AI Verdict": ""})
                cur = st.session_state[LK]
                up_df = up_df[~up_df["ID"].isin(cur["ID"])]
                st.session_state[LK] = pd.concat([cur, up_df], ignore_index=True)
                st.rerun()
            except Exception:
                st.error("Could not read that file. Use a CSV downloaded from this GameLog.")

NBA_HOW_TEXT = """
    ### How the NBA Simulator Works
    * **Same workflow as NFL:** Quick-Load a game from today's ESPN slate (or pick two teams), review the line, run 10,000 trials, and log and grade the game. Tiers, break-even (`52.4%`) and the neutral-first rule are identical.
    * **85/15 Market Blend:** 85% of each team's expected score comes from the Vegas line and total; 15% comes from TeamRankings points scored and allowed (season, home/away split, and a lighter Last-3 weight because 3 NBA games is a small sample).
    * **NBA Score Shape:** Scores are close to bell-shaped (no key numbers like the NFL). Each team's score has a standard deviation of about `10.5` points (scaled by the square root of the game total versus the day's average total) and the two teams are positively correlated, which gives a margin standard deviation of about `12` points, in line with commonly used NBA values. Ties go to simulated overtime periods.
    * **Rest instead of Weather:** The dropdown replaces weather. The app checks yesterday's ESPN scoreboard for back-to-backs. Standard back-to-backs are suggested as Neutral because markets already price them. The `-1.5` value (a hand-set guess) is suggested only when the back-to-back is also a 3rd game in 4 nights, and is otherwise a manual override.
    * **Game Script:** Normal, Shootout, Grind or Blowout sets how strongly the two teams' scores move together and nudges how wide the scoring swings are (Grind a little tighter, Shootout a little wider, Blowout lowers the correlation). It changes the spread of outcomes, not the average. These values are hand-set, not fitted.
    * **Injuries:** ESPN's injury report plus each player's minutes and points per game (from ESPN's season leaderboard, matched by name and team) classify players as star, starter, rotation or depth. NBA injury news reaches the line fast, so the suggestion only offers a score deduction when ESPN's report is under 3 hours old and isn't a long-term note. Older reports get a variance-only option. A rotation player who is out (about 14-25 mpg) gets the small Rotation Player Out (-0.5) option only when the report is under 3 hours old; otherwise it stays neutral. A re-listed injury keeps its original report time. Otherwise it suggests a variance-only option. All presets are hand-set guesses, not fitted to data. If minutes data can't be matched, the card says so.
    * **Injury presets and the total (v60):** NBA injury presets keep their full effect on the point margin but only half of their effect on the combined total (`NBA_INJ_TOTAL_PASS = 0.5`). Rest already shifts the margin only.
    * **True tiers (v58):** Every play is stress-tested: the sim is re-run with the hand-set adjustments (rest, injury presets, weather / regression) cut in half, and the tier uses the lower of the two win probabilities. A game that has started is never a play. In the NBA, the rest card shifts the margin only, so a back-to-back no longer pushes the model toward the Under.
    * **Power-blend guard (v57):** The 15% power blend uses season-long ratings that still include players who are now out. Each team gets a lost-impact score from its out players (NBA: minutes lost / 48; NFL: QB1 = 1.0, starters 0.25 / 0.15). The power weight becomes `15% x (1 - lost impact)` using the worse team, so a depleted team can't create a fake edge. The result shows where the gap vs Vegas comes from, and the GameLog records the weight used, closing lines and CLV.
    * **Bias Correction:** Every run also simulates a market-only game on the same random draws and subtracts that baseline's lean from Cover %, Over % and Under %. Moneyline % and projected scores are not corrected.
    * **AI Review:** After a run, one tap sends the cards, result, ESPN injury notes and recent team headlines to Gemini for a second opinion (agree / disagree / unsure per card, plus an overall confirm / downgrade / pass). It can only pick presets that already exist, never changes your settings on its own, can't see line movement, and can be wrong. The verdict is saved in the GameLog so you can check later whether it helped.
    * **GameLog:** Separate from the NFL log. Logs the rest, script and injury settings, supports ESPN auto-grade, and has the iPhone-safe CSV box. It resets when the app restarts, so export it.
    * **Not fitted to data:** The model constants (score SD, correlation, rest and injury values) are reasonable starting points and are not tuned on NBA results. Treat the first few weeks as testing.
    """

# ---------- NBA main UI ----------
def render_nba(banner_ph):
    st.session_state.setdefault("nba_res", None)
    if "nba_gamelog" not in st.session_state or list(st.session_state["nba_gamelog"].columns) != LOG_COLS:
        st.session_state["nba_gamelog"] = pd.DataFrame(columns=LOG_COLS)
    tab_sim, tab_log, tab_how = st.tabs(["🎯 Simulate", "📒 GameLog", "ℹ️ How It Works"])
    with tab_sim:
        with st.spinner("Syncing TeamRankings, ESPN schedule & injuries..."):
            tr = load_nba_tr()
            inj_data = load_nba_injuries()
            slate = load_nba_slate()
        st.session_state["_nba_slate_games"] = {f"{g['away']}@{g['home']}": g for g in slate["games"]}
        banner_ph.markdown(_banner_html(slate["label"], "NBA"), unsafe_allow_html=True)
        _st = st.session_state.get("nba_tr_status", "live")
        if _st == "missing":
            st.warning("⚠️ TeamRankings NBA data unavailable — running on Vegas lines only (lower confidence). Tap Sync Live Data to retry.")
        elif _st == "stale":
            st.info("ℹ️ Live TeamRankings refresh failed — using the last successfully loaded data. Tap Sync Live Data to retry.")
        if not inj_data:
            st.warning("⚠️ Injury feed unavailable right now — injury cards can't be trusted. Tap Sync Live Data to retry.")

        _keys = list(st.session_state["_nba_slate_games"].keys())
        if _keys:
            if st.session_state.get("nba_slate_sel") not in _keys:
                st.session_state["nba_slate_sel"] = None
            _lbls = {k: _slate_label(st.session_state["_nba_slate_games"][k]) for k in _keys}
            select_only(st, "⚡ Quick-Load NBA Game (today & tomorrow)", _keys, index=None,
                        placeholder="Optional: pick a game to auto-fill teams & line",
                        format_func=lambda k: _lbls[k], key="nba_slate_sel", on_change=_nba_on_slate_change)
        _sa, _sh = st.session_state.get("nba_away_sel"), st.session_state.get("nba_home_sel")
        if (_sa and _sh and _sa != _sh and st.session_state.get("nba_line_src", "manual") == "manual"
                and st.session_state.get("nba_spr_in", NBA_DEFAULT_SPREAD) == NBA_DEFAULT_SPREAD
                and st.session_state.get("nba_tot_in", NBA_DEFAULT_TOTAL) == NBA_DEFAULT_TOTAL):
            _nba_set_lines(_sa, _sh)

        c1, c2 = st.columns(2)
        fmt = lambda t: NBA_DISPLAY.get(t, t)
        away_t = select_only(c1, "Away Team", NBA_TEAMS, index=None, placeholder="Please Select Away Team", key="nba_away_sel",
                             format_func=fmt, on_change=_nba_on_team_change)
        home_t = select_only(c2, "Home Team", NBA_TEAMS, index=None, placeholder="Please Select Home Team", key="nba_home_sel",
                             format_func=fmt, on_change=_nba_on_team_change)
        components.html(LOCK_JS, height=0)

        if away_t is None or home_t is None:
            st.info("Select both an away and a home team to load lines and injuries.")
        elif away_t == home_t:
            st.warning("Away and home team must be different.")
        else:
            c3, c4 = st.columns(2)
            st.session_state.setdefault("nba_spr_in", NBA_DEFAULT_SPREAD)
            st.session_state.setdefault("nba_tot_in", NBA_DEFAULT_TOTAL)
            h_sprd = c3.number_input("Home Team Spread", step=0.5, format="%.1f", key="nba_spr_in")
            ou_tot = c4.number_input("Game Total (O/U)", step=0.5, format="%.1f", key="nba_tot_in")
            _slate = st.session_state["_nba_slate_games"]
            _gkey = f"{away_t}@{home_t}"
            _loaded = st.session_state.get("_nba_line_loaded")
            if st.session_state.get("nba_line_src") == "espn" and _loaded:
                if (float(h_sprd), float(ou_tot)) == _loaded:
                    st.caption(f"📡 Live ESPN line loaded (home {h_sprd:+.1f} · O/U {ou_tot:.1f}) — still editable.")
                else:
                    st.caption(f"✏️ Edited — ESPN had home {_loaded[0]:+.1f} · O/U {_loaded[1]:.1f}.")
            elif not _slate:
                st.caption("✍️ Manual line — ESPN's schedule/odds couldn't be loaded. Enter the spread and total, or tap Sync Live Data to retry.")
            elif _gkey not in _slate:
                st.caption("✍️ Manual line — this matchup isn't on today's or tomorrow's ESPN slate. Enter the spread and total.")
            else:
                st.caption("✍️ Manual line — ESPN hasn't posted odds for this game yet. Enter or edit the spread and total.")
            line_move_note("nba", _gkey, _slate.get(_gkey), away_t, home_t, h_sprd, ou_tot)

            _slate_totals = [g["total"] for g in slate["games"] if g.get("total")]
            avg_total = float(np.mean(_slate_totals)) if len(_slate_totals) >= 3 else NBA_AVG_TOTAL
            ok, a_pwr, h_pwr, a_sd, h_sd, pace_d = get_metrics_nba(tr, away_t, home_t, ou_tot, avg_total)
            a_sprd = 0.0 - h_sprd
            if h_sprd < 0:
                fav_txt = f"Home Fav: {fmt(home_t)} ({h_sprd:+.1f}) | Away Dog: {fmt(away_t)} ({a_sprd:+.1f})"
            elif h_sprd > 0:
                fav_txt = f"Away Fav: {fmt(away_t)} ({a_sprd:+.1f}) | Home Dog: {fmt(home_t)} ({h_sprd:+.1f})"
            else:
                fav_txt = f"Pick'em (0.0) — {fmt(away_t)} @ {fmt(home_t)}"
            g_info = _slate.get(_gkey)
            tip = g_info["dt"].astimezone(PT_ZONE).strftime("%a %b %d · %I:%M %p").replace(" 0", " ") + " PT" if g_info else "Tip-off time not on ESPN slate"
            pwr_txt = (f"{fmt(away_t)} Pwr <span class='pinned-code'>{a_pwr}</span> | {fmt(home_t)} Pwr <span class='pinned-code'>{h_pwr}</span> · "
                       if ok else "Power ratings unavailable (Vegas only) · ")
            st.markdown(
                f"<div class='pinned-strip'>🏀 <b>NBA · {slate['label']}</b> · 📌 <b>{fav_txt}</b> · <b>85% Vegas / 15% Power</b> · "
                f"{pwr_txt}SD <span class='pinned-code'>{a_sd}</span> · Pace <span class='pinned-code'>{pace_d:+.2f} poss</span><br>"
                f"🕒 <b>{tip}</b> · 🏟️ Indoor arena (no weather)</div>",
                unsafe_allow_html=True
            )

            _a_full, _h_full = NBA_ESPN.get(away_t, away_t), NBA_ESPN.get(home_t, home_t)
            a_plist = nba_annotate(inj_data.get(_a_full, []), g_info.get("away_gp") if g_info else None, away_t)
            h_plist = nba_annotate(inj_data.get(_h_full, []), g_info.get("home_gp") if g_info else None, home_t)
            rest_rec_lbl, rest_rec_why = nba_rest_rec(away_t, home_t, g_info["dt"] if g_info else None)
            s_rec_lbl, s_rec_why = nba_script_rec(h_sprd, ou_tot, pace_d, avg_total)

            st.markdown(
                "<div class='neutral-banner'>🛡️ <b>Neutral first:</b> most rest, injury and script info is already in the Vegas line. "
                "Leave these neutral and only adjust for breaking news the line hasn't absorbed. "
                "A star ruled out long before tip-off is normally priced in; use the <b>Priced In</b> options for variance only.</div>",
                unsafe_allow_html=True
            )
            w1, w2 = st.columns(2)
            with w1:
                rest_sel = select_only(st, "Rest / Schedule", NBA_REST_LABELS, key="nba_rest_sel")
                st.markdown(
                    f"<div class='live-card'><div class='live-card-hdr'>🛏️ Rest Check</div><div class='live-body'>{rest_rec_why}</div>"
                    f"<span class='live-pick'>💡 Suggested (optional): {rest_rec_lbl}</span></div>",
                    unsafe_allow_html=True
                )
                if st.session_state.get("nba_rest_sel", NBA_REST_LABELS[0]) != rest_rec_lbl:
                    st.button("✅ Use recommendation (optional)", key="use_rec_nba_rest", on_click=_apply_injury_rec,
                              args=("nba_rest_sel", rest_rec_lbl), use_container_width=True)
            with w2:
                script_sel = select_only(st, "Game Script", NBA_SCRIPT_LABELS, key="nba_corr_sel")
                st.markdown(
                    f"<div class='live-card'><div class='live-card-hdr'>📋 Game Script</div><div class='live-body'>{s_rec_why}</div>"
                    f"<span class='live-pick'>💡 Suggested (optional): {s_rec_lbl}</span></div>",
                    unsafe_allow_html=True
                )
                if st.session_state.get("nba_corr_sel", NBA_SCRIPT_LABELS[0]) != s_rec_lbl:
                    st.button("✅ Use recommendation (optional)", key="use_rec_nba_corr", on_click=_apply_injury_rec,
                              args=("nba_corr_sel", s_rec_lbl), use_container_width=True)
            i1, i2 = st.columns(2)
            with i1:
                a_inj = select_only(st, f"{fmt(away_t)} Injury", NBA_INJ_LABELS, key="nba_a_inj_sel")
                nba_render_injury_box(away_t, a_plist, "nba_a_inj_sel")
            with i2:
                h_inj = select_only(st, f"{fmt(home_t)} Injury", NBA_INJ_LABELS, key="nba_h_inj_sel")
                nba_render_injury_box(home_t, h_plist, "nba_h_inj_sel")

            ai_cards = [
                {"id": "rest", "title": "Rest / Schedule", "sel_key": "nba_rest_sel", "current": rest_sel, "suggested": rest_rec_lbl,
                 "why": rest_rec_why, "opts": {x: x for x in NBA_REST_LABELS}},
                {"id": "script", "title": "Game Script", "sel_key": "nba_corr_sel", "current": script_sel, "suggested": s_rec_lbl,
                 "why": s_rec_why, "opts": {x: x for x in NBA_SCRIPT_LABELS}},
                {"id": "away_injury", "title": f"{fmt(away_t)} Injury", "sel_key": "nba_a_inj_sel", "current": a_inj,
                 "suggested": nba_suggest_preset(a_plist)[0], "why": nba_suggest_preset(a_plist)[1], "opts": {x: x for x in NBA_INJ_LABELS}},
                {"id": "home_injury", "title": f"{fmt(home_t)} Injury", "sel_key": "nba_h_inj_sel", "current": h_inj,
                 "suggested": nba_suggest_preset(h_plist)[0], "why": nba_suggest_preset(h_plist)[1], "opts": {x: x for x in NBA_INJ_LABELS}},
            ]
            _lost_a, _lost_h = _nba_lost_impact(a_plist), _nba_lost_impact(h_plist)
            _tr_a, _tr_h = _nba_trade_names(a_plist), _nba_trade_names(h_plist)
            _inj_items = [(fmt(away_t), _lost_a), (fmt(home_t), _lost_h)]
            if _tr_a:
                _lost_a = 1.0
            if _tr_h:
                _lost_h = 1.0
            pwr_w = _power_weight(_lost_a, _lost_h)
            _pnote = _power_note(pwr_w, _inj_items)
            if _tr_a or _tr_h:
                _tm = ([f"{fmt(away_t)}: {', '.join(_tr_a)}"] if _tr_a else []) + ([f"{fmt(home_t)}: {', '.join(_tr_h)}"] if _tr_h else [])
                _pnote = (f"Roster changed by trade ({'; '.join(_tm)} not yet playing, not injuries) — season ratings are stale, "
                          f"so the power blend is set to 0% and the sim follows the market.")
            ai_facts = [
                f"League: NBA ({slate['label']})",
                f"Power-blend weight used: {pwr_w * 100:.0f}% (normal {POWER_BASE_W * 100:.0f}%)" + (f" — {_pnote}" if _pnote else ""),
                f"Tip-off: {tip}",
                f"League-average total on today's slate: {avg_total:.1f}; pace difference for this matchup: {pace_d:+.2f} possessions",
                f"{fmt(away_t)} injuries: {ai_inj_summary(a_plist)}",
                f"{fmt(home_t)} injuries: {ai_inj_summary(h_plist)}",
                f"{fmt(away_t)} ESPN injury notes: {ai_inj_notes(inj_data.get(_a_full, [])) or 'none'}",
                f"{fmt(home_t)} ESPN injury notes: {ai_inj_notes(inj_data.get(_h_full, [])) or 'none'}",
                f"Rest note: {rest_rec_why}",
            ]
            if _pnote:
                st.caption("⚖️ " + _pnote)
            _tip_warn((g_info or {}).get("dt"))
            _rl = [p.get("name") for p in (a_plist + h_plist) if p.get("relisted")]
            if _rl:
                ai_facts.append(f"Date reset: ESPN re-dated {', '.join(str(x) for x in _rl[:6])}, but they were already listed Out earlier, so this is not new news.")
            ai_news = [(fmt(away_t), (g_info or {}).get("away_id")), (fmt(home_t), (g_info or {}).get("home_id"))]

            if st.button("🚀 Run 10,000 Simulations", type="primary", use_container_width=True, key="nba_run"):
                ctx = {"ctx_wind": rest_sel, "ctx_script": script_sel, "ctx_a_inj": a_inj, "ctx_h_inj": h_inj}
                st.session_state["nba_res"] = nba_simulate(away_t, home_t, h_sprd, ou_tot, a_pwr, h_pwr, a_sd, h_sd,
                                                           script_sel, rest_sel, a_inj, h_inj, ctx=ctx, pwr_w=pwr_w,
                                                           started=_game_started((g_info or {}).get("dt")),
                                                           fresh_inj=(_nba_fresh_news(a_plist) or _nba_fresh_news(h_plist)))

            if st.session_state.get("nba_res"):
                r = st.session_state["nba_res"]
                st.divider()
                m1, m2, m3 = st.columns(3)
                m1.metric("Proj Score", f"{r['pa']:.1f} - {r['ph']:.1f}")
                m2.metric("Model Home Line", f"{r['ps']:+.1f}", delta=f"{r['ps'] - r['hs']:+.1f} vs Vegas", delta_color="off")
                m3.metric("Model Total", f"{r['pt']:.1f}", delta=f"{r['pt'] - r['ou']:+.1f} vs Vegas", delta_color="off")
                st.write(f"**Moneyline Win % (full model, Fair Odds):** {fmt(r['at'])} **{r['aw']:.1f}%** (`{r['aml']}`) | {fmt(r['ht'])} **{r['hw']:.1f}%** (`{r['hml']}`)")
                _ae, _he, _oe, _ue = _eff_probs(r)
                b1, b2 = st.columns(2)
                b1.info(f"**ATS Cover % (stress-tested)**\n\n• {fmt(r['at'])} ({r['as']:+.1f}): **{_ae:.1f}%**\n\n• {fmt(r['ht'])} ({r['hs']:+.1f}): **{_he:.1f}%**")
                b2.info(f"**Total % (stress-tested)**\n\n• Over {r['ou']}: **{_oe:.1f}%**\n\n• Under {r['ou']}: **{_ue:.1f}%**")
                st.caption("Stress-tested = the lower of the full model and the run with the hand-set adjustments halved. Each side shows its own lower number, so a pair can sum to under 100%.")
                t_num = r["tier_num"]
                st.markdown(
                    f"<div class='tier-card-t{t_num}'><span class='tier-pill-t{t_num}'>🏆 {r['tr']}</span>"
                    f"<div class='tier-main-pick'>🎯 {r['bb']} — {r['bp']:.1f}% Win Prob (stress-tested)</div>"
                    f"<div class='tier-stats-row'>Edge vs Break-Even: <b>{r['edge']:+.1f}%</b> · "
                    f"Model Line: <b>{fmt(r['ht'])} {r['ps']:+.1f}</b> (Vegas {r['hs']:+.1f}) · "
                    f"Model Total: <b>{r['pt']:.1f}</b> (Vegas {r['ou']})</div>"
                    f"<div class='tier-why-txt'>💡 {r['why']}</div></div>",
                    unsafe_allow_html=True
                )
                st.progress(min(1.0, max(0.0, r["bp"] / 100.0)))
                _render_gap_info(r, fmt)
                render_ai_review("NBA", "nba", r, ai_facts, ai_cards, fmt, ai_news)
                with st.expander("📋 Copy X / Twitter Post"):
                    _post = build_tweet(r, "", "🏀", "NBA")
                    st.code(_post, language="text")
                    st.caption(f"{_x_len(_post)}/280 · tap the copy icon on the box, then paste into X.")
                if st.button("📝 Log Game", use_container_width=True, key="nba_log_btn"):
                    _d = (g_info["dt"].astimezone(ET_ZONE).date() if g_info else datetime.now(ET_ZONE).date()).strftime("%Y-%m-%d")
                    new_row = build_log_row({**r, "ai_verdict": ai_verdict_text("nba", r, ai_cards)}, _d)
                    gl = st.session_state["nba_gamelog"]
                    gl = gl[gl["ID"] != new_row["ID"]]
                    st.session_state["nba_gamelog"] = pd.concat([gl, pd.DataFrame([new_row])[LOG_COLS]], ignore_index=True)
                    st.success("Saved to the NBA GameLog! Grade it in the 📒 GameLog tab after the game.")

            render_report_box(f"DEGEN SIM LAB · NBA · {slate['label']}",
                              f"{fmt(away_t)} @ {fmt(home_t)} · home spread {h_sprd:+.1f} · total {ou_tot} · tip {tip}",
                              ai_facts, ai_cards, st.session_state.get("nba_res"), fmt, "nba")
    with tab_log:
        render_nba_log_tab()
    with tab_how:
        st.markdown(NBA_HOW_TEXT)

# ===================== v50: AI REVIEW (Gemini + Google Search) =====================
GEMINI_BASE = "https://generativelanguage.googleapis.com/v1beta"
GEMINI_DEFAULT_MODEL = "gemini-3.1-flash-lite"

def _secret(name, default=None):
    try:
        v = st.secrets.get(name, default)
    except Exception:
        return default
    return default if v in (None, "") else v

def _search_on():
    return str(_secret("GEMINI_SEARCH", "off")).strip().lower() in ("on", "true", "1", "yes")

def _gemini_models_available(key):
    """Flash-family models this key can call (text generation), newest/lighter first. Raises on failure."""
    resp = requests.get(f"{GEMINI_BASE}/models", params={"pageSize": 100}, headers={"x-goog-api-key": key}, timeout=10)
    resp.raise_for_status()
    names = []
    for m in resp.json().get("models", []):
        n = str(m.get("name", "")).replace("models/", "")
        if ("flash" in n and "generateContent" in (m.get("supportedGenerationMethods") or [])
                and not any(x in n for x in ("image", "tts", "live", "audio", "embedding", "preview", "exp"))):
            names.append(n)
    return sorted(names, key=lambda n: ("lite" not in n, n), reverse=False)

def _gemini_chain(key):
    """Models to try in order: the ones named in GEMINI_MODEL (comma separated) that exist, then other fast models."""
    configured = [m.strip() for m in str(_secret("GEMINI_MODEL", GEMINI_DEFAULT_MODEL)).split(",") if m.strip()]
    try:
        avail = _gemini_models_available(key)
    except Exception:
        return configured[:3]
    chain = [m for m in configured if m in avail]
    for m in avail:
        if m not in chain:
            chain.append(m)
    return (chain or configured)[:3]

def _gemini_generate(prompt, key, search=False, chain=None):
    chain = chain or _gemini_chain(key)
    notes = []
    for model in chain:
        body = {"contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {"temperature": 0.2, "maxOutputTokens": 1500, "thinkingConfig": {"thinkingLevel": "low"}}}
        if search:
            body["tools"] = [{"google_search": {}}]
        headers = {"x-goog-api-key": key, "Content-Type": "application/json"}
        resp = None
        for _try in range(2):
            try:
                resp = requests.post(f"{GEMINI_BASE}/models/{model}:generateContent", headers=headers, json=body, timeout=25)
            except requests.exceptions.Timeout:
                resp = None
                break
            if resp.status_code == 400 and "thinking" in str(resp.text).lower() and "thinkingConfig" in body["generationConfig"]:
                body["generationConfig"].pop("thinkingConfig")
                continue
            break
        if resp is None:
            notes.append(f"{model}: no answer in 25s")
            continue
        if resp.status_code in (404, 429, 500, 503):
            try:
                emsg = str(resp.json().get("error", {}).get("message", ""))[:90]
            except Exception:
                emsg = ""
            if resp.status_code == 429 and search:
                raise RuntimeError("Google Search isn't included in the free tier for newer Gemini models. Set GEMINI_SEARCH = \"off\" "
                                   "in Secrets, or enable billing on the key's Google project.")
            notes.append(f"{model}: HTTP {resp.status_code} {emsg}".replace(key, "***"))
            continue
        if resp.status_code != 200:
            try:
                emsg = str(resp.json().get("error", {}).get("message", ""))[:160]
            except Exception:
                emsg = ""
            raise RuntimeError(f"Gemini HTTP {resp.status_code}: {emsg}".strip().replace(key, "***"))
        cands = (resp.json().get("candidates") or [])
        parts = ((cands[0].get("content") or {}).get("parts") or []) if cands else []
        text = "".join(str(p.get("text", "")) for p in parts if isinstance(p, dict))
        if not text.strip():
            notes.append(f"{model}: empty answer")
            continue
        sources, seen = [], set()
        for ch in ((cands[0].get("groundingMetadata") or {}).get("groundingChunks") or []):
            w = ch.get("web") or {}
            uri = w.get("uri")
            if uri and uri not in seen:
                seen.add(uri)
                sources.append((str(w.get("title") or uri)[:80], uri))
        return {"text": text, "sources": sources[:5], "model": model}
    raise RuntimeError("No Gemini model answered — " + "; ".join(notes) + ". Try again in a minute.")

def gemini_diagnose():
    """Troubleshooting: lists the Flash models this key can use and times a tiny request on each of the first three."""
    key = str(_secret("GEMINI_API_KEY", "")).strip()
    lines = []
    try:
        avail = _gemini_models_available(key)
        lines.append("Models this key can call: " + (", ".join(avail[:8]) or "none found"))
    except Exception as ex:
        return [f"Couldn't list models: {type(ex).__name__}: {str(ex)[:120]}".replace(key, "***")]
    for m in _gemini_chain(key):
        t0 = _time.time()
        try:
            r_ = requests.post(f"{GEMINI_BASE}/models/{m}:generateContent", headers={"x-goog-api-key": key, "Content-Type": "application/json"},
                               json={"contents": [{"parts": [{"text": "Reply with the single word OK."}]}],
                                     "generationConfig": {"maxOutputTokens": 20}}, timeout=25)
            lines.append(f"{m}: HTTP {r_.status_code} in {_time.time() - t0:.1f}s")
        except Exception as ex:
            lines.append(f"{m}: {type(ex).__name__} after {_time.time() - t0:.1f}s")
    return lines

@st.cache_data(ttl=1800, show_spinner=False)
def _gemini_call(prompt, search=False):
    key = _secret("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("GEMINI_API_KEY not found in Secrets")
    return _gemini_generate(prompt, str(key).strip(), search)

@st.cache_data(ttl=1200, show_spinner=False)
def _fetch_team_news(sport, team_id):
    url = f"https://site.api.espn.com/apis/site/v2/sports/{LEAGUE_PATH[sport]}/news"
    resp = requests.get(url, params={"team": team_id, "limit": 6}, headers={"User-Agent": "Mozilla/5.0"}, timeout=4)
    resp.raise_for_status()
    out = []
    for a in (resp.json().get("articles") or [])[:6]:
        if isinstance(a, dict) and a.get("headline"):
            out.append({"headline": str(a["headline"])[:140], "date": str(a.get("published", ""))[:10]})
    return out

def ai_news_facts(sport, items):
    """Recent ESPN headlines per team (free). Fail-soft: missing news just means fewer facts."""
    out = []
    for label, tid in items:
        if not tid:
            continue
        try:
            arts = _fetch_team_news(sport, str(tid))
        except Exception:
            arts = []
        if arts:
            out.append(f"{label} recent ESPN headlines: " + " | ".join(f"{x['headline']} ({x['date']})" for x in arts[:5]))
    return out

def ai_inj_notes(raw_list):
    """ESPN's own injury comments with their dates, for Out/Doubtful players."""
    out = []
    for p in (raw_list or []):
        if p.get("status") in ("Out", "Doubtful", "out", "doubtful") and p.get("note"):
            out.append(f"{p.get('name')}: {p['note']} (updated {str(p.get('date', ''))[:10]})")
    return "; ".join(out[:6])

def _extract_json(text):
    t = re.sub(r"^```(?:json)?|```$", "", str(text).strip(), flags=re.M).strip()
    i, j = t.find("{"), t.rfind("}")
    if i < 0 or j <= i:
        raise ValueError("reply had no JSON")
    return _json.loads(t[i:j + 1])

def _plain(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", str(s))).strip()

def ai_inj_summary(plist):
    out = []
    for p in plist[:8]:
        bits = [f"{p.get('name')} ({p.get('pos', '')}) {p.get('status')}"]
        if p.get("role"):
            extra = p["role"]
            if p.get("mpg") is not None:
                extra += f", {p['mpg']:.0f} mpg"
            if p.get("share") is not None:
                extra += f", {p['share']:.0f}% snaps"
            bits.append(f"[{extra}]")
        if p.get("avail") in ("long", "recent", "new"):
            bits.append(f"[{p['avail']}]")
        if p.get("trade"):
            bits.append("[trade pending — not an injury; roster changed]")
        if p.get("age") is not None:
            bits.append("[" + _age_txt(p["age"]) + (", BREAKING" if p.get("breaking") else "") + (", ESPN re-dated this entry; first seen earlier" if p.get("relisted") else "") + "]")
        out.append(" ".join(bits))
    return "; ".join(out) if out else "none listed"

def ai_pick_options(r, disp=None):
    d = disp or (lambda x: x)
    return [f"{d(r['at'])} {r['as']:+.1f}", f"{d(r['ht'])} {r['hs']:+.1f}", f"Over {r['ou']}", f"Under {r['ou']}", "PASS"]

def _ai_prompt(sport, r, facts, cards, picks, search=False):
    today = datetime.now(PT_ZONE).strftime("%A %B %d, %Y")
    news_rule = ("- Use Google Search to look for news from the last 48 hours on these teams and players (injury status, lineups, rest, weather). Do not rely on memory for current-season facts."
                 if search else
                 "- You do NOT have web search. Use ONLY the facts, injury notes and headlines provided below, and do not rely on memory for current-season facts. If they don't show when news broke, answer 'unsure'.")
    L = [
        f"You are a skeptical sports-betting analyst giving a SECOND OPINION on a Monte Carlo simulator's recommendation cards. Today is {today} (US Pacific).",
        f"Game: {r['at']} @ {r['ht']} ({sport}). Vegas: home spread {r['hs']:+.1f}, total {r['ou']}.",
        "",
        "RULES:",
        news_rule,
        "- The Vegas line already contains most public information. Absences reported more than about 3 hours ago, and all long-term injuries, are already in the line: the right setting for them is neutral / Healthy / a 'Priced In' option.",
        "- Back-to-back games are on the public NBA schedule and are already priced into opening lines: default to Neutral (0.0) on Rest / Schedule. Prefer a non-neutral rest preset only for specific unpriced travel / flight-delay news or a stacked schedule (3rd game in 4 nights) shown in the facts.",
        "- A deduction preset (any injury preset with an 'Off' or 'Opp' point value, or containing 'Late') is allowed ONLY if a source or injury note dated within the last 3 hours shows a player was newly ruled out. Otherwise never choose one.",
        "- The facts state the power-blend weight used. If it was reduced because of injuries, the simulator is already leaning on the market. If the simulator's edge still looks driven by season-long ratings while a team is missing several starters, answer 'downgrade' or 'pass'.",
        "- Each verdict is about the card's CURRENT setting: 'agree' if the current setting is reasonable, 'disagree' only if a different allowed preset is clearly better. The app's suggestion is only a reference; do not agree with it by default.",
        "- For each card you may ONLY choose a preset from that card's allowed list, copied exactly. Otherwise leave the preset empty.",
        "- Use confidence 'high' only if several independent facts agree. If the simulator's best play is below 53.5% (Tier 3), the overall action should be 'pass' unless the facts show the simulator is missing something important.",
        "- If you cannot find evidence, answer 'unsure'. Never invent players, injuries, quotes, dates or numbers.",
        "- You cannot see line movement or the closing line; do not claim to know the line is soft or sharp.",
        "- Reply with ONE JSON object only, no markdown.",
        "",
        "SIMULATOR RESULT:",
        f"- Projected score {r['at']} {r['pa']:.1f} - {r['ht']} {r['ph']:.1f}; model home line {r['ps']:+.1f}; model total {r['pt']:.1f}",
        f"- Cover %: {r['at']} {r['ac']:.1f} / {r['ht']} {r['hc']:.1f}; Over {r['ov']:.1f} / Under {r['un']:.1f}",
        f"- Best play: {r['bb']} at {r['bp']:.1f}% ({r['tr']}); break-even is 52.4%, Tier 2 starts at 53.5%, Tier 1 at 56%",
        (f"- Stress test: the full model gave {r.get('bp_full', r['bp']):.1f}% and {r['bp_half']:.1f}% with the hand-set adjustments halved; the best-play number above is the lower, stress-tested one" if r.get("bp_half") is not None else "- Stress test: n/a"),
        "",
        "FACTS:",
    ] + [f"- {_plain(x)}" for x in facts] + ["", "CARDS:"]
    for c in cards:
        L.append(f"- id={c['id']} | {c['title']} | CURRENT setting (judge this): {c['current']} | app suggests (reference only): {c['suggested']} | app reason: {_plain(c['why'])[:300]}")
        L.append(f"  allowed presets: {' ; '.join(c['opts'].keys())}")
    L += ["", f"ALLOWED PICKS: {' ; '.join(picks)}", "",
          "JSON SHAPE:",
          '{"cards":{"<card id>":{"verdict":"agree|disagree|unsure","preset":"<exact allowed text or empty>","reason":"<=200 chars"}},'
          '"overall":{"action":"confirm|downgrade|pass|unsure","pick":"<one allowed pick>","confidence":"low|medium|high","reason":"<=300 chars"},'
          '"news":["<=4 short items, each with the date it was reported"]}',
          "'confirm' = the evidence supports the simulator's best play as shown; 'downgrade' = the play is weaker than shown; 'pass' = no bet."]
    return "\n".join(L)

def _is_deduction_preset(preset):
    """v57: any injury preset that changes a team's expected score (NFL or NBA), plus anything labeled Late."""
    if "Late" in preset:
        return True
    for own, opp in ((INJ_OWN, INJ_OPP), (NBA_INJ_OWN, NBA_INJ_OPP)):
        if own.get(preset, 0.0) != 0.0 or opp.get(preset, 0.0) != 0.0:
            return True
    return False

def _ai_validate(obj, cards, picks):
    out = {"cards": {}, "news": [], "overall": {}}
    oc = obj.get("cards") if isinstance(obj.get("cards"), dict) else {}
    for c in cards:
        x = oc.get(c["id"]) if isinstance(oc.get(c["id"]), dict) else {}
        verdict = str(x.get("verdict", "unsure")).strip().lower()
        if verdict not in ("agree", "disagree", "unsure"):
            verdict = "unsure"
        preset = str(x.get("preset", "")).strip()
        if verdict != "disagree" or preset not in c["opts"] or preset == c["current"]:
            preset = ""
        if _is_deduction_preset(preset) and preset != str(c["suggested"]):
            preset = ""          # a deduction preset is only allowed when it is the app's own brand-new-news suggestion
        out["cards"][c["id"]] = {"verdict": verdict, "preset": preset, "reason": _plain(x.get("reason", ""))[:240]}
    o = obj.get("overall") if isinstance(obj.get("overall"), dict) else {}
    action = str(o.get("action", "unsure")).strip().lower()
    if action not in ("confirm", "downgrade", "pass", "unsure"):
        action = "unsure"
    conf = str(o.get("confidence", "low")).strip().lower()
    if conf not in ("low", "medium", "high"):
        conf = "low"
    pick = str(o.get("pick", "")).strip()
    pick = pick if pick in picks else ""
    if action == "pass":
        pick = "PASS"
    out["overall"] = {"action": action, "confidence": conf, "pick": pick, "reason": _plain(o.get("reason", ""))[:400]}
    news = obj.get("news") if isinstance(obj.get("news"), list) else []
    out["news"] = [_plain(n)[:220] for n in news[:5] if str(n).strip()]
    return out

def _ai_sig(r, cards):
    return (r["at"], r["ht"], r["hs"], r["ou"], r["bb"], round(r["bp"], 1), tuple(str(c["current"]) for c in cards))

def ai_verdict_text(prefix, r, cards):
    """Compact AI verdict for the GameLog; empty if no review exists for the current result and settings."""
    ai = st.session_state.get(f"{prefix}_ai")
    if not ai or ai.get("sig") != _ai_sig(r, cards):
        return ""
    o = ai["res"]["overall"]
    s_ = f"{o['action']}/{o['confidence']}" + (f" → {o['pick']}" if o.get("pick") else "")
    dis = [cid for cid, v in ai["res"]["cards"].items() if v["verdict"] == "disagree"]
    return s_ + (f" | disagrees: {','.join(dis)}" if dis else "")

def render_ai_review(sport, prefix, r, facts, cards, disp=None, news=None):
    st.markdown("#### 🤖 AI Review")
    search = _search_on()
    st.caption("Mode: Gemini + Google Search" if search else "Mode: free Gemini + ESPN injury notes and team headlines (no web search)")
    key = _secret("GEMINI_API_KEY")
    if not key:
        st.info("To turn on AI Review, add GEMINI_API_KEY to your app's Secrets (Settings → Secrets).")
        return
    picks = ai_pick_options(r, disp)
    sig = _ai_sig(r, cards)
    if st.button("🤖 AI Review All Cards", use_container_width=True, key=f"{prefix}_ai_btn"):
        st.session_state.pop(f"{prefix}_ai_err", None)
        try:
            with st.spinner("Asking Gemini (up to about a minute)..."):
                all_facts = list(facts) + ai_news_facts(sport.lower(), news or [])
                raw = _gemini_call(_ai_prompt(sport, r, all_facts, cards, picks, search), search)
                res = _ai_validate(_extract_json(raw["text"]), cards, picks)
            st.session_state[f"{prefix}_ai"] = {"sig": sig, "res": res, "sources": raw["sources"], "model": raw["model"]}
        except Exception as ex:
            st.session_state[f"{prefix}_ai_err"] = f"{type(ex).__name__}: {str(ex)[:220]}".replace(str(key), "***")
    if st.session_state.get(f"{prefix}_ai_err"):
        st.warning(f"AI Review didn't complete — {st.session_state[f'{prefix}_ai_err']}")
    with st.expander("🔧 Troubleshoot Gemini"):
        st.caption("Lists the models your key can use and times a tiny request on each.")
        if st.button("Run connection test", key=f"{prefix}_ai_diag"):
            with st.spinner("Testing..."):
                st.session_state[f"{prefix}_ai_diag_out"] = gemini_diagnose()
        for _ln in st.session_state.get(f"{prefix}_ai_diag_out", []):
            st.write(_ln)
    ai = st.session_state.get(f"{prefix}_ai")
    if not ai:
        return
    if ai["sig"] != sig:
        st.caption("The result or settings changed since the last AI review. Tap the button again to refresh it.")
        return
    res, o = ai["res"], ai["res"]["overall"]
    head = {"confirm": ("success", "✅ Confirms the simulator"), "downgrade": ("warning", "⬇️ Downgrade — weaker than it looks"),
            "pass": ("warning", "🚫 Pass"), "unsure": ("info", "❔ Unsure")}[o["action"]]
    getattr(st, head[0])(f"**{head[1]}** · confidence {o['confidence']}" + (f" · pick: **{o['pick']}**" if o["pick"] else "") + (f"\n\n{o['reason']}" if o["reason"] else ""))
    icon = {"agree": "✅", "disagree": "⚠️", "unsure": "❔"}
    for c in cards:
        v = res["cards"][c["id"]]
        st.markdown(f"{icon[v['verdict']]} **{c['title']}** — {v['verdict']}" + (f": {v['reason']}" if v["reason"] else ""))
        if v["preset"]:
            st.button(f"Use AI preset: {v['preset']}", key=f"{prefix}_ai_use_{c['id']}", on_click=_apply_injury_rec,
                      args=(c["sel_key"], c["opts"][v["preset"]]), use_container_width=True)
    if res["news"]:
        st.markdown("**Recent news it found:**\n" + "\n".join(f"- {n}" for n in res["news"]))
    if ai["sources"]:
        st.markdown("**Sources:** " + " · ".join(f"[{t}]({u})" for t, u in ai["sources"]))
    st.caption(f"Second opinion from {ai['model']}" + (" with Google Search" if search else " using ESPN notes and headlines") +
               ". It can be wrong, can't see line movement, and never changes your settings by itself.")

def build_report(title, line_text, facts, cards, r=None, disp=None, prefix=None):
    """Plain-text copy of everything on the Simulate tab (inputs, cards, result, AI review)."""
    d = disp or (lambda x: x)
    L = [title, line_text, ""]
    L += [f"- {_plain(f)}" for f in facts]
    L += ["", "CARDS"]
    for c in cards:
        L.append(f"- {c['title']}: set to {c['current']} | suggested: {c['suggested']} | {_plain(c['why'])}")
    if r:
        L += ["", "RESULT",
              f"Projected score (full model): {d(r['at'])} {r['pa']:.1f} - {d(r['ht'])} {r['ph']:.1f}",
              f"Model home line {r['ps']:+.1f} (Vegas {r['hs']:+.1f}); model total {r['pt']:.1f} (Vegas {r['ou']}) — full model",
              f"Moneyline (full model): {d(r['at'])} {r['aw']:.1f}% ({r['aml']}) | {d(r['ht'])} {r['hw']:.1f}% ({r['hml']})",
              f"Cover (stress-tested): {d(r['at'])} {r['as']:+.1f} {_eff_probs(r)[0]:.1f}% | {d(r['ht'])} {r['hs']:+.1f} {_eff_probs(r)[1]:.1f}%",
              f"Total (stress-tested): Over {r['ou']} {_eff_probs(r)[2]:.1f}% | Under {r['ou']} {_eff_probs(r)[3]:.1f}%",
              f"{r['tr']} — {r['bb']} at {r['bp']:.1f}% stress-tested (edge {r['edge']:+.1f}% vs break-even)",
              _plain(r["why"])]
        if r.get("bp_half") is not None:
            _hn = " and ".join(r.get("half_names") or []) or "hand-set adjustments"
            L += ["", f"STRESS TEST (full model -> with the {_hn} halved; the card and tier use the lower number per side)",
                  f"- Spread: {d(r['at'])} {r['as']:+.1f} {r['ac']:.1f}% -> {r['ac_h']:.1f}% | {d(r['ht'])} {r['hs']:+.1f} {r['hc']:.1f}% -> {r['hc_h']:.1f}%",
                  f"- Total: Over {r['ou']} {r['ov']:.1f}% -> {r['ov_h']:.1f}% | Under {r['ou']} {r['un']:.1f}% -> {r['un_h']:.1f}%",
                  f"- Best play {r['bb']}: {r.get('bp_full', r['bp']):.1f}% full model, {r['bp_half']:.1f}% halved, {r['bp']:.1f}% used"]
            if r.get("pwr_w") is not None and r.get("pwr_shift_h") is not None:
                L.append(f"- Power-blend weight {r['pwr_w'] * 100:.0f}% (normal {POWER_BASE_W * 100:.0f}%); gap vs Vegas in home-margin points (+ favors {d(r['ht'])}): "
                         f"power blend {r['pwr_shift_h']:+.1f}, rest / injury / other {r['adj_shift_h']:+.1f}")
        ai = st.session_state.get(f"{prefix}_ai") if prefix else None
        if ai and ai.get("sig") == _ai_sig(r, cards):
            o = ai["res"]["overall"]
            L += ["", f"AI REVIEW ({ai.get('model', '')}): {o['action']} / {o['confidence']}" + (f" / pick {o['pick']}" if o["pick"] else ""), o["reason"]]
            for c in cards:
                v = ai["res"]["cards"][c["id"]]
                L.append(f"- {c['title']}: {v['verdict']}" + (f" — {v['reason']}" if v["reason"] else "") + (f" (suggests {v['preset']})" if v["preset"] else ""))
            L += [f"- News: {n}" for n in ai["res"]["news"]]
    return "\n".join(x for x in L if x is not None)

def render_report_box(*args, **kwargs):
    with st.expander("📋 Copy full report"):
        st.caption("Tap the copy icon at the top right of the box, then paste anywhere.")
        st.code(build_report(*args, **kwargs), language="text")

def _use_current_line(prefix, away, home):
    if prefix == "nba":
        _nba_set_lines(away, home)
        st.session_state["nba_res"] = None
    else:
        _set_lines(away, home)
        st.session_state["res"] = None

def line_move_note(prefix, gkey, g_info, away, home, h_sprd, ou_tot):
    """Tracks ESPN's line for this game during the session and offers a one-tap refresh when it moves."""
    if not g_info or g_info.get("home_spread") is None or g_info.get("total") is None:
        return
    cur = (float(g_info["home_spread"]), float(g_info["total"]))
    hist = st.session_state.setdefault(f"_{prefix}_line_hist", {}).setdefault(gkey, [])
    if not hist or (hist[-1][1], hist[-1][2]) != cur:
        hist.append((datetime.now(PT_ZONE).strftime("%I:%M %p").lstrip("0"), cur[0], cur[1]))
    if len(hist) > 1:
        st.caption("📈 ESPN line moves this session: " + " → ".join(f"{t}: home {s:+.1f} / {o:.1f}" for t, s, o in hist[-4:]))
    if (float(h_sprd), float(ou_tot)) != cur:
        st.caption(f"ESPN now shows home {cur[0]:+.1f} · O/U {cur[1]:.1f}; your inputs are home {float(h_sprd):+.1f} · O/U {float(ou_tot):.1f}.")
        st.button("🔄 Use current ESPN line (clears the last result)", key=f"{prefix}_use_cur_line", on_click=_use_current_line,
                  args=(prefix, away, home), use_container_width=True)

_gl_boot()
if "gamelog" not in st.session_state or list(st.session_state.gamelog.columns) != LOG_COLS:
    st.session_state.gamelog = pd.DataFrame(columns=LOG_COLS)
st.session_state.setdefault("res", None)
_gl_save()

# Compact Mobile-Friendly Header Banner + Visible Sync & Reset Buttons
banner_ph = st.empty()
sport_pick = st.radio("Sport", ["🏈 NFL", "🏀 NBA"], horizontal=True, key="sport_sel", label_visibility="collapsed")
IS_NBA = sport_pick == "🏀 NBA"
banner_ph.markdown(_banner_html(sport="NBA" if IS_NBA else "NFL"), unsafe_allow_html=True)
b_sync, b_reset = st.columns(2)
if b_sync.button("🔄 Sync Live Data", use_container_width=True):
    st.cache_data.clear()
    st.session_state["tr_fail_ts"] = 0.0
    st.session_state.pop("_snap_fail", None)
    for _k in ("_sb_fail_nfl", "_sb_fail_nba", "_inj_fail", "_wx_fail", "_nba_inj_fail", "_nba_stat_fails",
               "_nba_stat_streak", "_nba_stat_break", "_nba_stat_err", "_nba_lead_fail"):
        st.session_state.pop(_k, None)
    st.session_state["nba_tr_fail_ts"] = 0.0
    st.rerun()
if b_reset.button("🧹 Reset Simulator", use_container_width=True):
    st.session_state.res = None
    st.session_state["away_sel"] = None
    st.session_state["home_sel"] = None
    st.session_state["wind_sel"] = 0.0
    st.session_state["corr_sel"] = 0.20
    st.session_state["a_inj_sel"] = "Healthy (0.0)"
    st.session_state["h_inj_sel"] = "Healthy (0.0)"
    st.session_state["roof_sel"] = "Closed"
    st.session_state["slate_sel"] = None
    st.session_state["spr_in"] = DEFAULT_SPREAD
    st.session_state["tot_in"] = DEFAULT_TOTAL
    st.session_state["line_src"] = "manual"
    st.session_state["_line_loaded"] = None
    _nba_reset_all()
    st.session_state["_nba_csv_open"] = False
    st.rerun()

if IS_NBA:
    render_nba(banner_ph)
    _gl_save()
    st.stop()

tab_sim, tab_log, tab_how = st.tabs(["🎯 Simulate", "📒 GameLog", "ℹ️ How It Works"])

with tab_sim:
    with st.spinner("Syncing TeamRankings, ESPN schedule & stadium forecast..."):
        tr = load_tr()
        inj_data = load_espn_injuries()
        sched = load_espn_schedule()
        slate = load_espn_slate()

    if not inj_data:
        st.warning("⚠️ Injury feed unavailable right now — injury cards can't be trusted. Tap Sync Live Data to retry.")

    week_label = slate.get("label", "")
    week_badge = f"NFL {week_label}" if week_label else ""
    st.session_state["_slate_games"] = {f"{g['away']}@{g['home']}": g for g in slate.get("games", [])}
    banner_ph.markdown(_banner_html(week_badge), unsafe_allow_html=True)

    _tr_status = st.session_state.get("tr_status", "live")
    if _tr_status == "missing":
        st.warning("⚠️ TeamRankings power & pace data unavailable — running on Vegas lines only (lower confidence). Tap Sync Live Data to retry.")
    elif _tr_status == "stale":
        st.info("ℹ️ Live TeamRankings refresh failed — using the last successfully loaded data. Tap Sync Live Data to retry.")

    _slate_keys = list(st.session_state["_slate_games"].keys())
    if _slate_keys:
        if st.session_state.get("slate_sel") not in _slate_keys:
            st.session_state["slate_sel"] = None
        _slate_lbls = {k: _slate_label(st.session_state["_slate_games"][k]) for k in _slate_keys}
        select_only(st, "⚡ Quick-Load Live Slate Game", _slate_keys, index=None,
                    placeholder="Optional: pick a game to auto-fill teams & line",
                    format_func=lambda k: _slate_lbls[k], key="slate_sel", on_change=_on_slate_change)

    # If a game had no ESPN line yet, pick it up automatically once ESPN posts it (never overwrites typed numbers)
    _sa, _sh = st.session_state.get("away_sel"), st.session_state.get("home_sel")
    if (_sa and _sh and _sa != _sh and st.session_state.get("line_src", "manual") == "manual"
            and st.session_state.get("spr_in", DEFAULT_SPREAD) == DEFAULT_SPREAD
            and st.session_state.get("tot_in", DEFAULT_TOTAL) == DEFAULT_TOTAL):
        _set_lines(_sa, _sh)

    c1, c2 = st.columns(2)
    away_t = select_only(c1, "Away Team", TEAMS, index=None, placeholder="Please Select Away Team", key="away_sel", on_change=_on_team_change)
    home_t = select_only(c2, "Home Team", TEAMS, index=None, placeholder="Please Select Home Team", key="home_sel", on_change=_on_team_change)
    components.html(LOCK_JS, height=0)

    if away_t is None or home_t is None:
        st.info("Select both an away and a home team to load lines, weather and injuries.")
    elif away_t == home_t:
        st.warning("Away and home team must be different.")
    else:

        c3, c4 = st.columns(2)
        st.session_state.setdefault("spr_in", DEFAULT_SPREAD)
        st.session_state.setdefault("tot_in", DEFAULT_TOTAL)
        h_sprd = c3.number_input("Home Team Spread", step=0.5, format="%.1f", key="spr_in")
        ou_tot = c4.number_input("Game Total (O/U)", step=0.5, format="%.1f", key="tot_in")
        _loaded = st.session_state.get("_line_loaded")
        if st.session_state.get("line_src") == "espn" and _loaded:
            if (float(h_sprd), float(ou_tot)) == _loaded:
                st.caption(f"📡 Live ESPN line loaded (home {h_sprd:+.1f} · O/U {ou_tot:.1f}) — still editable.")
            else:
                st.caption(f"✏️ Edited — ESPN had home {_loaded[0]:+.1f} · O/U {_loaded[1]:.1f}.")
        elif not st.session_state["_slate_games"]:
            st.caption("✍️ Manual line — ESPN's schedule/odds couldn't be loaded. Enter the spread and total, or tap Sync Live Data to retry.")
        elif f"{away_t}@{home_t}" not in st.session_state["_slate_games"]:
            st.caption("✍️ Manual line — this matchup isn't on ESPN's current slate. Enter the spread and total.")
        else:
            st.caption("✍️ Manual line — ESPN hasn't posted odds for this game yet. Enter or edit the spread and total.")
        line_move_note("nfl", f"{away_t}@{home_t}", st.session_state["_slate_games"].get(f"{away_t}@{home_t}"), away_t, home_t, h_sprd, ou_tot)

        ok, a_pwr, h_pwr, a_sd, h_sd, pace_d, reg_a, reg_h = get_metrics(tr, away_t, home_t, ou_tot)

        a_sprd = 0.0 - h_sprd
        a_veg = (ou_tot / 2.0) - (a_sprd / 2.0)
        h_veg = (ou_tot / 2.0) - (h_sprd / 2.0)

        if h_sprd < 0:
            fav_txt = f"Home Fav: {home_t} ({h_sprd:+.1f}) | Away Dog: {away_t} ({a_sprd:+.1f})"
        elif h_sprd > 0:
            fav_txt = f"Away Fav: {away_t} ({a_sprd:+.1f}) | Home Dog: {home_t} ({h_sprd:+.1f})"
        else:
            fav_txt = f"Pick'em (0.0) — {away_t} @ {home_t}"

        # Auto-resolve Kickoff Date, Hour & Stadium TZ cleanly without extra input widgets
        auto_d, auto_t, st_tz_str, found_on_sched = get_auto_kickoff_stadium_dt(away_t, home_t, sched)
        roof_open = False
        if home_t in RETRACTABLE_ROOFS:
            roof_choice = st.radio("Roof Status (retractable)", ["Closed", "Open"], horizontal=True, key="roof_sel")
            roof_open = roof_choice == "Open"
        wx_info = load_kickoff_weather(
            home_t,
            auto_d.strftime("%Y-%m-%d"),
            auto_t.strftime("%H:%M"),
            roof_open
        )
        sched_src = "ESPN Kickoff" if found_on_sched else "Est. Kickoff"

        # Pinned Info Strip containing Matchup Line, Power Ratings, Pace, and Kickoff Date/Time/TZ
        st.markdown(
            f"<div class='pinned-strip'>"
            f"{('🏈 <b>' + week_badge + '</b> · ') if week_badge else ''}"
            f"📌 <b>{fav_txt}</b> · <b>85% Vegas / 15% Power (50/50 Szn+L3)</b> · "
            f"{away_t} Pwr <span class='pinned-code'>{a_pwr}</span> (SD <span class='pinned-code'>{a_sd}</span>) | "
            f"{home_t} Pwr <span class='pinned-code'>{h_pwr}</span> (SD <span class='pinned-code'>{h_sd}</span>) | "
            f"Pace <span class='pinned-code'>{pace_d:+.2f}s</span><br>"
            f"🕒 <b>{wx_info['kickoff_display']}</b> ({sched_src}) · 🏟️ {wx_info['venue']}"
            f"</div>",
            unsafe_allow_html=True
        )
        if not ok:
            a_pwr, h_pwr = a_veg, h_veg

        # Stadium kickoff forecast feeds into Game Script recommendation

        w_map = {0.0: "Dome / Calm (0.0)", -1.0: "12–15 mph (-1.0)", -2.5: "16–20 mph (-2.5)", -4.5: "20+ mph / Snow (-4.5)"}
        s_map = {0.20: "Normal Script (+0.20)", 0.35: "Shootout (+0.35)", -0.15: "Run Heavy (-0.15)", -0.25: "Blowout (-0.25)"}

        a_full, h_full = TEAM_TO_ESPN.get(away_t, away_t), TEAM_TO_ESPN.get(home_t, home_t)
        a_plist = annotate_injuries(inj_data.get(a_full, []), a_full)
        h_plist = annotate_injuries(inj_data.get(h_full, []), h_full)
        a_rec_preset, _a_why = suggest_preset(a_plist)
        h_rec_preset, _h_why = suggest_preset(h_plist)
        _inj_net = INJ_OWN[a_rec_preset] + INJ_OWN[h_rec_preset] + INJ_OPP[a_rec_preset] + INJ_OPP[h_rec_preset]
        s_rec_val, s_rec_lbl, s_rec_why = get_script_rec(h_sprd, ou_tot, pace_d, wx_info, _inj_net)

        _wx_why = wx_info["why"]
        if ou_tot <= LOW_TOTAL_GUARD and wx_info["rec_val"] < 0:
            _wx_why += f" Total is already low ({ou_tot}) — the line likely prices this in, so don't stack extra deductions."

        st.markdown(
            "<div class='neutral-banner'>🛡️ <b>Neutral first:</b> most weather, injury and script info is already in the Vegas line. "
            "Leave these neutral and only adjust for breaking news the line hasn't absorbed. "
            "Backup QB starting? Use <b>QB1 Out — Priced In (0.0 | +15% SD)</b>.</div>",
            unsafe_allow_html=True
        )

        # Clean V18 2x2 Grid Layout with each read-only scouting card directly below its associated dropdown
        w1, w2 = st.columns(2)
        with w1:
            wind = select_only(st, "Weather / Wind", list(w_map.keys()), format_func=lambda x: w_map[x], key="wind_sel")
            st.markdown(
                f"<div class='live-card'>"
                f"<div class='live-card-hdr'>🌤️ Kickoff Forecast ({wx_info['tz_abbr']})</div>"
                f"<div class='live-body'>{_wx_why}</div>"
                f"<span class='live-pick'>💡 Suggested (optional): {wx_info['rec_lbl']}</span>"
                f"</div>",
                unsafe_allow_html=True
            )
            if st.session_state.get("wind_sel", 0.0) != wx_info["rec_val"]:
                st.button("✅ Use recommendation (optional)", key="use_rec_wind", on_click=_apply_injury_rec,
                          args=("wind_sel", wx_info["rec_val"]), use_container_width=True)

        with w2:
            corr = select_only(st, "Game Script", list(s_map.keys()), format_func=lambda x: s_map[x], key="corr_sel")
            st.markdown(
                f"<div class='live-card'>"
                f"<div class='live-card-hdr'>📋 Game Script & Weather Impact</div>"
                f"<div class='live-body'>{s_rec_why}</div>"
                f"<span class='live-pick'>💡 Suggested (optional): {s_rec_lbl}</span>"
                f"</div>",
                unsafe_allow_html=True
            )
            if st.session_state.get("corr_sel", 0.20) != s_rec_val:
                st.button("✅ Use recommendation (optional)", key="use_rec_corr", on_click=_apply_injury_rec,
                          args=("corr_sel", s_rec_val), use_container_width=True)

        i1, i2 = st.columns(2)
        with i1:
            a_inj_lbl = select_only(st, f"{away_t} Injury", INJ_LABELS, key="a_inj_sel")
            render_team_injury_box(away_t, inj_data, "a_inj_sel", a_plist)

        with i2:
            h_inj_lbl = select_only(st, f"{home_t} Injury", INJ_LABELS, key="h_inj_sel")
            render_team_injury_box(home_t, inj_data, "h_inj_sel", h_plist)

        week_for_game = week_label if f"{away_t}@{home_t}" in st.session_state["_slate_games"] else ""
        a_net_inj, h_net_inj = _split_total_effect(INJ_OWN[a_inj_lbl] + INJ_OPP[h_inj_lbl], INJ_OWN[h_inj_lbl] + INJ_OPP[a_inj_lbl])
        a_sd_eff = a_sd * INJ_SDM[a_inj_lbl]
        h_sd_eff = h_sd * INJ_SDM[h_inj_lbl]

        ai_cards = [
            {"id": "weather", "title": "Weather / Wind", "sel_key": "wind_sel", "current": w_map[wind], "suggested": wx_info["rec_lbl"],
             "why": _wx_why, "opts": {v: k for k, v in w_map.items()}},
            {"id": "script", "title": "Game Script", "sel_key": "corr_sel", "current": s_map[corr], "suggested": s_rec_lbl,
             "why": s_rec_why, "opts": {v: k for k, v in s_map.items()}},
            {"id": "away_injury", "title": f"{away_t} Injury", "sel_key": "a_inj_sel", "current": a_inj_lbl, "suggested": a_rec_preset,
             "why": _a_why, "opts": {x: x for x in INJ_LABELS}},
            {"id": "home_injury", "title": f"{home_t} Injury", "sel_key": "h_inj_sel", "current": h_inj_lbl, "suggested": h_rec_preset,
             "why": _h_why, "opts": {x: x for x in INJ_LABELS}},
        ]
        _lost_a, _lost_h = _nfl_lost_impact(a_plist), _nfl_lost_impact(h_plist)
        pwr_w = _power_weight(_lost_a, _lost_h)
        _pnote = _power_note(pwr_w, [(away_t, _lost_a), (home_t, _lost_h)])
        ai_facts = [
            f"League: NFL {week_for_game}".strip(),
            f"Power-blend weight used: {pwr_w * 100:.0f}% (normal {POWER_BASE_W * 100:.0f}%)" + (f" — {_pnote}" if _pnote else ""),
            f"Kickoff: {wx_info['kickoff_display']} at {wx_info['venue']}",
            f"Forecast note: {wx_info['why']}",
            f"Pace difference vs league average: {pace_d:+.2f} seconds per play (positive = slower)",
            f"{away_t} injuries: {ai_inj_summary(a_plist)}",
            f"{home_t} injuries: {ai_inj_summary(h_plist)}",
            f"{away_t} ESPN injury notes: {ai_inj_notes(inj_data.get(a_full, [])) or 'none'}",
            f"{home_t} ESPN injury notes: {ai_inj_notes(inj_data.get(h_full, [])) or 'none'}",
        ]
        _rl = [p.get("name") for p in (a_plist + h_plist) if p.get("relisted")]
        if _rl:
            ai_facts.append(f"Date reset: ESPN re-dated {', '.join(str(x) for x in _rl[:6])}, but they were already listed Out earlier, so this is not new news.")
        _sg = st.session_state["_slate_games"].get(f"{away_t}@{home_t}") or {}
        ai_news = [(away_t, _sg.get("away_id")), (home_t, _sg.get("home_id"))]
        if _pnote:
            st.caption("⚖️ " + _pnote)
        _tip_warn(_sg.get("dt"))

        if st.button("🚀 Run 10,000 Simulations", type="primary", use_container_width=True):
            rng = np.random.default_rng()
            n_sims = 10000
            vw = 1.0 - pwr_w                                  # v57: power weight is reduced when key players are out
            am = max(3.0, vw * a_veg + (1 - vw) * a_pwr - pace_d * 0.225 + wind / 2.0 + reg_a + a_net_inj)
            hm = max(3.0, vw * h_veg + (1 - vw) * h_pwr - pace_d * 0.225 + wind / 2.0 + reg_h + h_net_inj)

            z1, z2 = rng.standard_normal(n_sims), rng.standard_normal(n_sims)
            sa, sh = run_game_sim(am, hm, a_sd_eff, h_sd_eff, corr, z1, z2, rng, n_sims)

            # Market-only baseline on the SAME draws: removes the engine's built-in shape bias so edges come only from real inputs
            sa_n, sh_n = run_game_sim(a_veg, h_veg, a_sd, h_sd, corr, z1, z2, rng, n_sims)
            base_ac, base_ov = cover_over_pcts(sa_n, sh_n, h_sprd, ou_tot)
            shift_ats = float(np.clip(base_ac - 50.0, -8.0, 8.0))
            shift_tot = float(np.clip(base_ov - 50.0, -8.0, 8.0))

            away_win_pct = float(np.mean(sa > sh) * 100.0)
            home_win_pct = float(np.mean(sh > sa) * 100.0)

            mg = sh - sa
            tot = sa + sh
            hc = np.sum((mg + h_sprd) > 0)
            ac = np.sum((mg + h_sprd) < 0)
            ov = np.sum(tot > ou_tot)
            un = np.sum(tot < ou_tot)

            raw_a_cov = ac / max(1, hc + ac) * 100
            raw_ov = ov / max(1, ov + un) * 100
            a_cov = float(np.clip(raw_a_cov - shift_ats, 0.0, 100.0))
            h_cov = 100.0 - a_cov
            ov_p = float(np.clip(raw_ov - shift_tot, 0.0, 100.0))
            un_p = 100.0 - ov_p
            pa, ph = float(np.mean(sa)), float(np.mean(sh))
            sim_h_sprd = pa - ph

            bets = {
                f"{away_t} {a_sprd:+.1f}": a_cov,
                f"{home_t} {h_sprd:+.1f}": h_cov,
                f"Over {ou_tot}": ov_p,
                f"Under {ou_tot}": un_p
            }
            # v58 stress test: same draws, hand-set adjustments (wind, regression, injury presets) cut in half
            _fresh_inj = _nfl_fresh_news(a_plist) or _nfl_fresh_news(h_plist)
            _k_inj = NFL_STRESS_KEEP_FRESH if _fresh_inj else NFL_STRESS_KEEP        # v65: fresh starter news gets a lighter haircut
            am_s = max(3.0, vw * a_veg + (1 - vw) * a_pwr - pace_d * 0.225 + 0.5 * (wind / 2.0 + reg_a) + _k_inj * a_net_inj)
            hm_s = max(3.0, vw * h_veg + (1 - vw) * h_pwr - pace_d * 0.225 + 0.5 * (wind / 2.0 + reg_h) + _k_inj * h_net_inj)
            if abs(wind) + abs(reg_a) + abs(reg_h) + abs(a_net_inj) + abs(h_net_inj) > 0:
                sa_s, sh_s = run_game_sim(am_s, hm_s, a_sd_eff, h_sd_eff, corr, z1, z2, rng, n_sims)
                raw_ac_s, raw_ov_s = cover_over_pcts(sa_s, sh_s, h_sprd, ou_tot)
                ac_s = float(np.clip(raw_ac_s - shift_ats, 0.0, 100.0))
                ov_s = float(np.clip(raw_ov_s - shift_tot, 0.0, 100.0))
            else:
                ac_s, ov_s = a_cov, ov_p                    # v64: nothing hand-set to stress, so copy the full model
            bets_s = [ac_s, 100.0 - ac_s, ov_s, 100.0 - ov_s]
            _eff = {k: min(v_, bets_s[i_]) for i_, (k, v_) in enumerate(bets.items())}     # v62: stress-tested probability per bet
            bb = max(_eff, key=_eff.get)
            bp = _eff[bb]
            bp_full = bets[bb]
            bp_half = bets_s[list(bets.keys()).index(bb)]
            edge_vs_be = bp - 52.4
            _started = _game_started(_sg.get("dt"))
            _half_names = (["weather"] if wind != 0 else []) + (["injury presets" + (" (only 25% cut: fresh news)" if _fresh_inj else "")] if (abs(a_net_inj) + abs(h_net_inj)) > 0 else []) \
                + (["red-zone / turnover regression"] if (abs(reg_a) + abs(reg_h)) > 0.05 else [])
            tier_num, tr_lbl, why = _gate_tier(bp_full, bp_half, _started, _half_names)

            st.session_state.res = {
                "at": away_t, "ht": home_t, "as": a_sprd, "hs": h_sprd, "ou": ou_tot,
                "pa": pa, "ph": ph, "ps": sim_h_sprd, "pt": pa + ph,
                "aw": away_win_pct, "hw": home_win_pct,
                "aml": prob_to_american(away_win_pct), "hml": prob_to_american(home_win_pct),
                "ac": a_cov, "hc": h_cov, "ov": ov_p, "un": un_p,
                "bb": bb, "bp": bp, "edge": edge_vs_be, "tier_num": tier_num, "tr": tr_lbl, "why": why,
                "raw_un": 100.0 - raw_ov, "shift_tot": shift_tot, "shift_ats": shift_ats,
                "week": week_for_game, "ctx_wind": w_map[wind], "ctx_script": s_map[corr],
                "ctx_a_inj": a_inj_lbl, "ctx_h_inj": h_inj_lbl,
                "pwr_w": pwr_w,
                "pwr_shift_h": pwr_w * ((h_pwr - h_veg) - (a_pwr - a_veg)),
                "adj_shift_h": float((reg_h - reg_a) + (h_net_inj - a_net_inj)),
                "bp_half": bp_half, "bp_full": bp_full, "started": bool(_started), "tier_raw": _tier_of(bp_full), "half_names": _half_names,
                "ac_h": ac_s, "hc_h": 100.0 - ac_s, "ov_h": ov_s, "un_h": 100.0 - ov_s
            }

        if st.session_state.res:
            r = st.session_state.res
            st.divider()
            m1, m2, m3 = st.columns(3)
            m1.metric("Proj Score", f"{r['pa']:.1f} - {r['ph']:.1f}")
            m2.metric("Model Home Line", f"{r['ps']:+.1f}", delta=f"{r['ps'] - r['hs']:+.1f} vs Vegas", delta_color="off")
            m3.metric("Model Total", f"{r['pt']:.1f}", delta=f"{r['pt'] - r['ou']:+.1f} vs Vegas", delta_color="off")

            st.write(f"**Moneyline Win % (full model, Fair Odds):** {r['at']} **{r['aw']:.1f}%** (`{r['aml']}`) | {r['ht']} **{r['hw']:.1f}%** (`{r['hml']}`)")
            _ae, _he, _oe, _ue = _eff_probs(r)
            b1, b2 = st.columns(2)
            b1.info(f"**ATS Cover % (stress-tested)**\n\n• {r['at']} ({r['as']:+.1f}): **{_ae:.1f}%**\n\n• {r['ht']} ({r['hs']:+.1f}): **{_he:.1f}%**")
            b2.info(f"**Total % (stress-tested)**\n\n• Over {r['ou']}: **{_oe:.1f}%**\n\n• Under {r['ou']}: **{_ue:.1f}%**")
            st.caption("Stress-tested = the lower of the full model and the run with the hand-set adjustments halved. Each side shows its own lower number, so a pair can sum to under 100%.")

            # Eye-Catching Tier Bet Callout Card
            t_num = r["tier_num"]
            card_cls = f"tier-card-t{t_num}"
            pill_cls = f"tier-pill-t{t_num}"
            st.markdown(
                f"<div class='{card_cls}'>"
                f"<span class='{pill_cls}'>🏆 {r['tr']}</span>"
                f"<div class='tier-main-pick'>🎯 {r['bb']} — {r['bp']:.1f}% Win Prob (stress-tested)</div>"
                f"<div class='tier-stats-row'>"
                f"Edge vs Break-Even: <b>{r['edge']:+.1f}%</b> · "
                f"Model Line: <b>{r['ht']} {r['ps']:+.1f}</b> (Vegas {r['hs']:+.1f}) · "
                f"Model Total: <b>{r['pt']:.1f}</b> (Vegas {r['ou']})"
                f"</div>"
                f"<div class='tier-why-txt'>💡 {r['why']}</div>"
                f"</div>",
                unsafe_allow_html=True
            )
            st.progress(min(1.0, max(0.0, r['bp'] / 100.0)))
            _render_gap_info(r)
            render_ai_review("NFL", "nfl", r, ai_facts, ai_cards, news=ai_news)

            with st.expander("📋 Copy X / Twitter Post"):
                _post = build_tweet(r, r.get("week", ""))
                st.code(_post, language="text")
                st.caption(f"{_x_len(_post)}/280 · tap the copy icon on the box, then paste into X.")

            if st.button("📝 Log Game", use_container_width=True):
                new_row = build_log_row({**r, "ai_verdict": ai_verdict_text("nfl", r, ai_cards)}, auto_d.strftime("%Y-%m-%d"))
                gl = st.session_state.gamelog
                gl = gl[gl["ID"] != new_row["ID"]]
                st.session_state.gamelog = pd.concat([gl, pd.DataFrame([new_row])[LOG_COLS]], ignore_index=True)
                st.success("Saved to GameLog! Grade it in the 📒 GameLog tab after the game.")

        render_report_box(f"DEGEN SIM LAB · NFL {week_for_game}".strip(),
                          f"{away_t} @ {home_t} · home spread {h_sprd:+.1f} · total {ou_tot}",
                          ai_facts, ai_cards, st.session_state.res, None, "nfl")

with tab_log:
    st.markdown(LOG_CSS, unsafe_allow_html=True)
    st.markdown(
        "<div class='lab-banner'><div class='lab-title'>📒 GameLog</div>"
        "<div class='lab-sub'>Pre-game sim projections · tiered bets · post-game HIT / MISS grading</div></div>",
        unsafe_allow_html=True
    )
    log_df = st.session_state.gamelog

    if len(log_df) == 0:
        st.info("No games logged yet. Run a simulation and tap **📝 Log Game**.")
    else:
        gdf = log_df[log_df["Status"] == "Graded"]
        s1, s2, s3 = st.columns(3)
        s1.metric("Logged", len(log_df))
        s2.metric("Graded", len(gdf))
        ml_h = int((gdf["ML Result"] == "HIT").sum()); ml_m = int((gdf["ML Result"] == "MISS").sum())
        s3.metric("ML Record", f"{ml_h}-{ml_m}")

        tcols = st.columns(3)
        for t, col in zip((1, 2, 3), tcols):
            h, m, p = _tier_record(gdf, t) if len(gdf) else (0, 0, 0)
            rate = f"{h / (h + m) * 100:.0f}%" if (h + m) else "—"
            col.markdown(
                f"<div class='sum-card sum-t{t}'><div class='sum-lbl'>Tier {t}</div>"
                f"<div class='sum-big'>{h}-{m}{('-' + str(p)) if p else ''}</div>"
                f"<div class='sum-sub'>Hit rate {rate}</div></div>",
                unsafe_allow_html=True
            )

        _ag = st.session_state.pop("_ag_msg", None)
        if _ag:
            getattr(st, _ag[0])(_ag[1])
        if int((log_df["Status"] == "Pending").sum()) > 0:
            if st.button("🔄 Auto-Grade Completed Games", use_container_width=True, type="primary"):
                _n_done, _n_left, _reached = auto_grade_pending()
                if not _reached:
                    st.session_state["_ag_msg"] = ("warning", "Couldn't reach ESPN scores right now. Try again in a minute, or grade manually below.")
                elif _n_done:
                    st.session_state["_ag_msg"] = ("success", f"Graded {_n_done} game{'s' if _n_done != 1 else ''}."
                                                   + (f" {_n_left} not final yet." if _n_left else ""))
                else:
                    st.session_state["_ag_msg"] = ("info", f"No finished games found yet — {_n_left} still pending.")
                st.rerun()

        with st.expander("🏁 Grade a Game (enter final score)", expanded=len(log_df[log_df["Status"] == "Pending"]) > 0):
            ids = list(log_df["ID"])
            lbl = {rw["ID"]: f"{rw['Game Date']} · {rw['Matchup']} ({rw['Status']})" for _, rw in log_df.iterrows()}
            pend = [i for i in ids if lbl[i].endswith("(Pending)")]
            order = pend + [i for i in ids if i not in pend]
            sel = select_only(st, "Game", order, format_func=lambda x: lbl[x], key="grade_sel")
            sel_row = log_df[log_df["ID"] == sel].iloc[0]
            g1, g2 = st.columns(2)
            fa = g1.number_input(f"{sel_row['Away']} Final", min_value=0, step=1, value=0, key=f"fa_{sel}")
            fh = g2.number_input(f"{sel_row['Home']} Final", min_value=0, step=1, value=0, key=f"fh_{sel}")
            gb1, gb2 = st.columns(2)
            if gb1.button("✅ Grade Game", use_container_width=True, type="primary"):
                ml_r, sp_r, tt_r = grade_log_row(sel_row, int(fa), int(fh))
                ix = st.session_state.gamelog.index[st.session_state.gamelog["ID"] == sel][0]
                st.session_state.gamelog.loc[ix, ["Final Away", "Final Home", "ML Result", "Spread Result", "Total Result", "Status"]] = [
                    int(fa), int(fh), ml_r, sp_r, tt_r, "Graded"
                ]
                st.rerun()
            if gb2.button("🗑️ Remove Game", use_container_width=True):
                st.session_state.gamelog = st.session_state.gamelog[st.session_state.gamelog["ID"] != sel].reset_index(drop=True)
                st.rerun()

        _log_persist_note()
        render_clv_box("gamelog", "nfl")
        render_calibration_box("gamelog")
        view = st.radio("Show", ["All", "Pending", "Graded"], horizontal=True, label_visibility="collapsed")
        show = log_df.copy()
        if view != "All":
            show = show[show["Status"] == view]
        show = show.sort_values(["Game Date", "Logged At"], ascending=False)
        if len(show) == 0:
            st.caption("Nothing here yet.")
        for _, rw in show.iterrows():
            render_log_card(rw)

        if not st.session_state.get("_csv_open"):
            if st.button("📋 Copy / Export GameLog CSV", use_container_width=True):
                st.session_state["_csv_open"] = True
                st.rerun()
        else:
            _csv_text = st.session_state.gamelog.to_csv(index=False)
            if st.button("✕ Close", use_container_width=True, key="csv_close_top"):
                st.session_state["_csv_open"] = False
                st.rerun()
            st.caption("Tap the copy icon on the box (or press and hold to select all), then paste into Notes or Files and save as nfl_gamelog.csv. "
                       "You can restore it later with the 📥 uploader below.")
            st.code(_csv_text, language="text")
            st.download_button("⬇️ Download as a file (iPhone may open a file preview)", _csv_text.encode("utf-8"),
                               "nfl_gamelog.csv", "text/csv", use_container_width=True)
            if st.button("✕ Close", use_container_width=True, key="csv_close_bottom"):
                st.session_state["_csv_open"] = False
                st.rerun()

    with st.expander("📥 Restore a saved GameLog CSV"):
        up = st.file_uploader("Upload nfl_gamelog.csv", type="csv", key="log_upload")
        if up is not None and st.button("Load Uploaded Log", use_container_width=True):
            try:
                up_df = pd.read_csv(up)
                for c in LOG_COLS:
                    if c not in up_df.columns:
                        up_df[c] = None
                up_df = up_df[LOG_COLS].fillna({"ML Result": "", "Spread Result": "", "Total Result": "", "Week": "",
                                                 "Wind Setting": "", "Script Setting": "", "Away Injury": "", "Home Injury": "", "AI Verdict": ""})
                cur = st.session_state.gamelog
                up_df = up_df[~up_df["ID"].isin(cur["ID"])]
                st.session_state.gamelog = pd.concat([cur, up_df], ignore_index=True)
                st.rerun()
            except Exception:
                st.error("Could not read that file. Use a CSV downloaded from this GameLog.")

with tab_how:
    st.markdown("""
    ### How Degen Sim Lab Works
    * **Auto-Resolved Stadium Kickoff & Forecast:** Automatically detects the home team's stadium, indoor/dome status, local timezone, and ESPN kickoff date/hour—displaying it in the pinned matchup bar and feeding wind, snow, and high rain probability (`>= 70%`) into both the **Weather** and **Game Script** live cards.
    * **Home Spread Convention:** Negative (`-`) = Home team is favored. Positive (`+`) = Home team is the underdog.
    * **85/15 Market Blend (50/50 Form):** Anchors 85% to Vegas implied totals and 15% to a 50/50 blend of regressed Season (`75% Szn / 25% Venue`) and Last-3-Games TeamRankings efficiency.
    * **Right-Skewed NFL Score Calibration:** Shapes score draws with realistic right-skew and maps onto an expanded NFL key-number table (`16, 19, 21, 23, 26, 27, 30, 34` included) with mean-drift correction.
    * **Smart Injury Routing:** Distinguishes already-priced-in injuries (`QB1 Out — Priced In`, `Def Starters Out — Priced In`) from unpriced late scratches, routing defensive adjustments to the opponent.
    * **Bias-Corrected Edges:** Every run also simulates a market-only game (no weather, injury, pace or power inputs) on the same random draws. Any lean that baseline shows with no real information (the score shape slightly favors Unders and underdogs) is subtracted from Cover %, Over % and Under %. Edges now come only from your real inputs: weather, game script, injuries, pace and power blend. Moneyline % and projected scores are unchanged.
    * **Script Follows Injuries:** If the recommended injury presets cut expected scoring by 1.5+ points combined, a Shootout script is downgraded to Normal so the script never contradicts an Under-leaning model total. OL presets only count confirmed starters (by snap share); a single starter plus a rotation lineman gets the small `-0.5` preset.
    * **Overtime Score Propagation:** Resolves regulation ties with simulated OT scores (`+3` FG / `+6` TD) that flow through Moneyline, ATS Cover %, and Over/Under %.
    * **Neutral First:** Weather, Game Script and Injury dropdowns start at neutral (`0.0 / +0.20 / Healthy`) because most of that information is already in the Vegas line. Each card shows a suggestion with an optional **✅ Use recommendation** button; there is no Apply All. Only adjust for breaking news the line hasn't absorbed, or pick `QB1 Out — Priced In (0.0 | +15% SD)` when a backup QB starts. With a total of `41.5` or lower, the card notes that the line already prices in weather/defensive script.
    * **Rain Amount Matters:** A high rain chance alone (`70%+`) keeps the small -1.0 weather deduction, but Game Script only flips to Run Heavy for moderate rainfall (`0.10+ in/hr` averaged over the kickoff window, or a `0.20+` burst) or `15+ mph` effective wind. The card shows the average and peak rain rate in inches/hour.
    * **Injury Stats Check:** Free nflverse snap-count data shows how many straight games each Out/Doubtful player has missed and how much of the game he normally plays. `2+` missed games (or no snaps this season) = already reflected in Last-3 stats and the line, so no extra adjustment. Low snap share (`under 30%`) = negligible impact in every case. Heavy-usage starters (`60%+`) get the full read. A starting QB who is out is always flagged as `QB1 Out — Priced In (0.0 | +15% SD)`. If the data can't be matched, the card says so and you can choose manually.
    * **Wind Rules:** The severe `-4.5` read needs sustained average wind of `20+ mph` (or snow / heavy cold precipitation). Gusts alone cap at the `-2.5` read. A `-1.0` read needs sustained wind of `12+ mph`, gusts of `22+ mph`, or steady rain. Dry breezy conditions (`9+ mph` / `18+ mph` gusts) show a pregame-monitor note with no deduction.
    * **Data Safety:** Failed TeamRankings, ESPN scoreboard, injury and weather loads are never cached. TeamRankings falls back to the last good data or Vegas-only mode; a failed injury feed shows a warning on the Simulate tab and a failed forecast shows a verify-pregame note. Failed feeds retry after about 60 seconds, or immediately with Sync Live Data.
    * **Retractable Roofs:** Arizona, Atlanta, Dallas, Houston and Indianapolis assume a closed roof. Use the **Roof Status** selector to switch to Open and load the outdoor forecast.
    * **Injury Presets:** Offensive linemen, skill players and defenders have separate presets (`OL Starter Out`, `Multiple OL Out`, `Skill Depth Player Out`). Use `Long-Term Out — Already in Stats` for players already out for weeks, and always verify starter vs. depth role.
    * **Reset:** Reset Simulator clears teams, results, lines, weather, script, injury and roof selections.
    * **Live ESPN Slate:** The banner shows the current NFL week. **⚡ Quick-Load Live Slate Game** fills both teams, the home spread and the total from ESPN in one tap; you can still pick any matchup with the team dropdowns and edit the numbers. If ESPN hasn't posted odds, the line shows as manual (`0.0 / 44.5`) until you type it or ESPN posts it.
    * **Clean Slate on Team Change:** Changing either team clears the previous result, loads the new line and puts Weather, Script and both Injury dropdowns back to neutral so one game's overrides never leak into the next.
    * **Copy X Post:** Under the tier card, **📋 Copy X / Twitter Post** gives a ready-to-paste post (projected score, model line and total, official play, win probability, edge vs break-even) kept under 280 characters.
    * **GameLog Export (iPhone-safe):** **📋 Copy / Export GameLog CSV** opens a box inside the GameLog tab. Tap its copy icon and paste into Notes or Files; **✕ Close** collapses it. A file download button is inside as a backup. Restore with the uploader.
    * **Auto-Grade:** **🔄 Auto-Grade Completed Games** pulls final scores from ESPN for every pending GameLog game and grades Moneyline, Spread and Total. Manual grading still works. The log also records the NFL week and the Weather, Script and Injury settings used.
    * **Version:** v68. Use **📋 Copy full report** at the bottom of the Simulate tab to copy everything on the page as plain text. After a run, tap **🤖 AI Review All Cards** for a Gemini second opinion (needs `GEMINI_API_KEY` in Secrets). It reads ESPN injury notes and team headlines for free; Google Search is optional and needs a billed Google project (`GEMINI_SEARCH = "on"`). Tap **🏀 NBA** under the banner for the NBA simulator (separate teams, lines, injuries and GameLog).
    * **NFL regression terms (v61):** The red-zone / turnover regression is halved and capped at +/-1.5 points per team (`NFL_REG_WEIGHT`, `NFL_REG_CAP`). A backup or third-string QB who is out (no snap history) no longer triggers the QB1 Out suggestion.
    * **Injury presets and the total (v59):** An injury preset keeps its full effect on the point margin, but only half of its effect on the combined total (`NFL_INJ_TOTAL_PASS = 0.5`), so one deduction can't create an Under on its own.
    * **True tiers (v58):** Every play is stress-tested: the sim is re-run with the hand-set adjustments (wind, injury presets, regression) cut in half, and the tier uses the lower of the two win probabilities. A game that has kicked off is never a play.
    * **Power-blend guard (v57):** The 15% power blend uses season-long ratings. Each team gets a lost-impact score from out players (QB1 = 1.0, skill / OL starters 0.25, defensive starters 0.15) and the power weight becomes `15% x (1 - lost impact)` using the worse team. A caption shows when it is reduced, and the result shows where the gap vs Vegas comes from.
    * **Bet Tiers:** **Tier 1** (`56.0%+` Strong), **Tier 2** (`53.5%–55.9%` Playable), **Tier 3** (`<53.5%` Pass). Break-even at `-110` odds is `52.4%`.
    """)

_gl_save()