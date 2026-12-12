import streamlit as st
import numpy as np
import pandas as pd
import requests
from io import StringIO
from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo
import streamlit.components.v1 as components

st.set_page_config(page_title="Degen Lab Sim", page_icon="🏈", layout="centered")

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

# Team dropdowns: select-only (no typing / no on-screen keyboard)
TEAM_LOCK_CSS = """
<style>
div[data-baseweb="select"] input[aria-label="Away Team"],
div[data-baseweb="select"] input[aria-label="Home Team"] {
    caret-color: transparent !important;
    cursor: pointer !important;
    user-select: none !important;
}
div[data-baseweb="select"] input[aria-label="Away Team"]::selection,
div[data-baseweb="select"] input[aria-label="Home Team"]::selection { background: transparent; }
</style>
"""
st.markdown(TEAM_LOCK_CSS, unsafe_allow_html=True)

LOCK_JS = """
<script>
(function() {
  const doc = window.parent.document;
  function lock() {
    doc.querySelectorAll('input[aria-label="Away Team"], input[aria-label="Home Team"]').forEach(function(el) {
      el.setAttribute('readonly', 'true');
      el.setAttribute('inputmode', 'none');
      el.setAttribute('autocomplete', 'off');
    });
  }
  lock();
  if (!window.parent.__teamLockObs) {
    window.parent.__teamLockObs = new MutationObserver(lock);
    window.parent.__teamLockObs.observe(doc.body, {childList: true, subtree: true});
  }
})();
</script>
"""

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