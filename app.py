import streamlit as st
import numpy as np
import pandas as pd
import requests
from io import StringIO
from datetime import datetime

st.set_page_config(page_title="Degen Edge Sim", page_icon="🏈", layout="centered")

TEAMS = [
    "Arizona", "Atlanta", "Baltimore", "Buffalo", "Carolina", "Chicago",
    "Cincinnati", "Cleveland", "Dallas", "Denver", "Detroit", "Green Bay",
    "Houston", "Indianapolis", "Jacksonville", "Kansas City", "Las Vegas",
    "LA Chargers", "LA Rams", "Miami", "Minnesota", "New England",
    "New Orleans", "NY Giants", "NY Jets", "Philadelphia", "Pittsburgh",
    "San Francisco", "Seattle", "Tampa Bay", "Tennessee", "Washington"
]

S_UP = np.array([0, 2, 3, 6, 7, 9, 10, 12, 13, 14, 16, 17, 19, 20, 21, 23, 24, 26, 27, 28, 30, 31, 33, 34, 35, 37, 38, 41, 42, 45, 48, 51, 999], dtype=float)
S_VAL = np.array([0, 2, 3, 6, 7, 9, 10, 12, 13, 14, 16, 17, 19, 20, 21, 23, 24, 26, 27, 28, 30, 31, 33, 34, 35, 37, 38, 41, 42, 45, 48, 51, 55])

def map_score(x):
    return S_VAL[np.clip(np.searchsorted(S_UP, x, side="left"), 0, len(S_VAL) - 1)]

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

def get_metrics(tr, away, home):
    ap, hp, asd, hsd, pdlt, ra, rh, ok = 22.4, 22.4, 9.8, 9.8, 0.0, 0.0, 0.0, False
    if tr.get("off") is not None and tr.get("def") is not None:
        o, d = tr["off"], tr["def"]
        if away in o.index and home in o.index:
            ok = True
            ap = ((0.5 * o.loc[away, "S"] + 0.3 * o.loc[away, "A"] + 0.2 * o.loc[away, "L3"]) + (0.5 * d.loc[home, "S"] + 0.3 * d.loc[home, "H"] + 0.2 * d.loc[home, "L3"])) / 2.0
            hp = ((0.5 * o.loc[home, "S"] + 0.3 * o.loc[home, "H"] + 0.2 * o.loc[home, "L3"]) + (0.5 * d.loc[away, "S"] + 0.3 * d.loc[away, "A"] + 0.2 * d.loc[away, "L3"])) / 2.0
            asd = round(float(np.clip(8.8 + 0.25 * abs(o.loc[away, "L3"] - o.loc[away, "S"]) + 0.05 * ap, 8.2, 12.5)), 1)
            hsd = round(float(np.clip(8.8 + 0.25 * abs(o.loc[home, "L3"] - o.loc[home, "S"]) + 0.05 * hp, 8.2, 12.5)), 1)
    if tr.get("pace") is not None and away in tr["pace"].index and home in tr["pace"].index:
        p = tr["pace"]
        pdlt = round(float(((p.loc[away, "S"] + p.loc[home, "S"]) / 2.0) - p["S"].mean()), 2)
    if tr.get("rz") is not None and tr.get("to") is not None:
        rz, to = tr["rz"], tr["to"]
        if away in rz.index and home in rz.index and away in to.index and home in to.index:
            ra = ((0.565 - rz.loc[away, "S"] / 100.0) * 3.5) + (-to.loc[away, "S"] * 0.75)
            rh = ((0.565 - rz.loc[home, "S"] / 100.0) * 3.5) + (-to.loc[home, "S"] * 0.75)
    return ok, round(ap, 1), round(hp, 1), asd, hsd, pdlt, round(ra, 2), round(rh, 2)

st.session_state.setdefault("gamelog", pd.DataFrame(columns=["Date", "Matchup", "Vegas Line", "Model Line", "Edge", "O/U", "Model Tot", "Tot Edge", "Away ML %", "Home ML %", "Fair ML", "Best Play", "Tier", "Hit %"]))
st.session_state.setdefault("res", None)

st.title("🏈 Degen Edge Sim")
st.caption("10,000-Trial NFL Monte Carlo Betting Engine")

t_sim, t_log, t_how = st.tabs(["🏈 Simulate", f"📒 GameLog ({len(st.session_state.gamelog)})", "ℹ️ How It Works"])

with t_sim:
    with st.spinner("Syncing live TeamRankings stats..."):
        tr = load_tr()

    with st.container(border=True):
        st.subheader("1. Matchup & Vegas Lines")
        c1, c2 = st.columns(2)
        away_t = c1.selectbox("Away Team", TEAMS, index=15)
        home_t = c2.selectbox("Home Team", TEAMS, index=18)

        c3, c4 = st.columns(2)
        h_sprd = c3.number_input("Home Spread", value=-3.0, step=0.5, format="%.1f")
        ou_tot = c4.number_input("O/U Total", value=47.5, step=0.5, format="%.1f")

        a_sprd = -h_sprd
        a_veg = (ou_tot / 2.0) - (a_sprd / 2.0)
        h_veg = (ou_tot / 2.0) - (h_sprd / 2.0)
        ok, a_pwr, h_pwr, a_sd, h_sd, pace_d, reg_a, reg_h = get_metrics(tr, away_t, home_t)

        if ok:
            st.caption(f"🟢 Live Stats Active • {away_t}: Vegas {a_veg:.1f} / Pwr {a_pwr} • {home_t}: Vegas {h_veg:.1f} / Pwr {h_pwr}")
        else:
            st.caption("🟡 Offline Mode • Using Vegas implied team totals")
            a_pwr, h_pwr = a_veg, h_veg

    with st.expander("🌦️ Situational Adjustments (Weather, Script, Injuries)"):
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

    with st.expander("⚙️ Advanced Model Controls"):
        vw = st.slider("Vegas Weight (Default 85%)", 0.0, 1.0, 0.85, 0.05)
        o1, o2 = st.columns(2)
        a_pwr = o1.number_input(f"{away_t} Power", value=float(a_pwr), step=0.5)
        a_sd = o1.number_input(f"{away_t} Std Dev", value=float(a_sd), step=0.1)
        h_pwr = o2.number_input(f"{home_t} Power", value=float(h_pwr), step=0.5)
        h_sd = o2.number_input(f"{home_t} Std Dev", value=float(h_sd), step=0.1)
        pace_d = st.number_input("Pace Delta (sec/play)", value=float(pace_d), step=0.1)
        if st.button("📡 Sync Latest TeamRankings", use_container_width=True):
            st.cache_data.clear()
            st.rerun()

    b1, b2 = st.columns([3, 1])
    run_btn = b1.button("🚀 Run 10,000 Simulations", type="primary", use_container_width=True)
    if b2.button("🔄 Reset", use_container_width=True):
        st.session_state.res = None
        st.rerun()

    if run_btn:
        rng = np.random.default_rng()
        am = max(3.0, vw * a_veg + (1 - vw) * a_pwr - pace_d * 0.225 + wind / 2.0 + reg_a + a_inj)
        hm = max(3.0, vw * h_veg + (1 - vw) * h_pwr - pace_d * 0.225 + wind / 2.0 + reg_h + h_inj)
        sdb = 1.5 if qb_var else 0.0
        z1, z2 = rng.standard_normal(10000), rng.standard_normal(10000)
        sa = map_score(np.maximum(0.0, am + (corr * z1 + np.sqrt(max(0.0, 1 - corr**2)) * z2) * (a_sd + sdb)))
        sh = map_score(np.maximum(0.0, hm + z1 * (h_sd + sdb)))
        mg, tot = sh - sa, sa + sh
        hc, ac = np.sum((mg + h_sprd) > 0), np.sum((mg + h_sprd) < 0)
        ov, un = np.sum(tot > ou_tot), np.sum(tot < ou_tot)
        aw_cnt, hw_cnt = np.sum(sa > sh), np.sum(sh > sa)
        ties = int(np.sum(sa == sh))
        aw_p = aw_cnt / max(1, aw_cnt + hw_cnt) * 100
        hw_p = hw_cnt / max(1, aw_cnt + hw_cnt) * 100
        a_ml = prob_to_american(aw_p)
        h_ml = prob_to_american(hw_p)
        h_cov = hc / max(1, hc + ac) * 100
        a_cov = ac / max(1, hc + ac) * 100
        ov_p = ov / max(1, ov + un) * 100
        un_p = un / max(1, ov + un) * 100
        pa, ph = float(np.mean(sa)), float(np.mean(sh))
        bets = {f"{away_t} {a_sprd:+.1f}": a_cov, f"{home_t} {h_sprd:+.1f}": h_cov, f"Over {ou_tot}": ov_p, f"Under {ou_tot}": un_p}
        bb = max(bets, key=bets.get)
        bp = bets[bb]
        tr_lbl = "Tier 1 • Strong (56.0%+)" if bp >= 56.0 else ("Tier 2 • Lean (53.5-55.9%)" if bp >= 53.5 else "Tier 3 • Pass (<53.5%)")
        st.session_state.res = {
            "at": away_t, "ht": home_t, "as": a_sprd, "hs": h_sprd, "ou": ou_tot,
            "pa": pa, "ph": ph, "ps": pa - ph, "pt": pa + ph,
            "aw": aw_p, "hw": hw_p, "aml": a_ml, "hml": h_ml, "ties": ties,
            "ac": a_cov, "hc": h_cov, "ov": ov_p, "un": un_p,
            "bets": bets, "bb": bb, "bp": bp, "tr": tr_lbl,
            "ap": a_pwr, "hp": h_pwr, "av": a_veg, "hv": h_veg,
            "w": wind, "ai": a_inj, "hi": h_inj
        }

    if st.session_state.res:
        r = st.session_state.res
        with st.container(border=True):
            st.subheader(f"🎯 {r['bb']} ({r['bp']:.1f}%)")
            st.caption(f"Rating: {r['tr']}")
            st.progress(min(1.0, max(0.0, r['bp'] / 100.0)))
            st.caption("🟡 Break-Even (-110): 52.4%  |  🟠 Tier 2: 53.5%  |  🟢 Tier 1: 56.0%")

            m1, m2, m3 = st.columns(3)
            m1.metric("Proj Score", f"{r['pa']:.1f} - {r['ph']:.1f}")
            m2.metric("Model Line", f"{r['ps']:+.1f}", delta=f"{r['ps'] - r['hs']:+.1f} edge", delta_color="off")
            m3.metric("Model Total", f"{r['pt']:.1f}", delta=f"{r['pt'] - r['ou']:+.1f} edge", delta_color="off")

            with st.container(border=True):
                st.write("💰 Moneyline Win % & Fair Odds")
                ml1, ml2 = st.columns(2)
                ml1.metric(f"{r['at']} (Away)", f"{r['aw']:.1f}%", delta=f"Fair ML: {r['aml']}", delta_color="off")
                ml2.metric(f"{r['ht']} (Home)", f"{r['hw']:.1f}%", delta=f"Fair ML: {r['hml']}", delta_color="off")
                st.progress(min(1.0, max(0.0, r['aw'] / 100.0)))
                st.caption(f"No-vig implied odds • Ties excluded: {r['ties']} of 10,000 sims ({r['ties']/100:.1f}%)")

            g1, g2 = st.columns(2)
            with g1.container(border=True):
                st.write(f"🛡️ Spread Cover %\n\n• {r['at']} ({r['as']:+.1f}): {r['ac']:.1f}%\n\n• {r['ht']} ({r['hs']:+.1f}): {r['hc']:.1f}%")
            with g2.container(border=True):
                st.write(f"🔥 Game Total %\n\n• Over {r['ou']}: {r['ov']:.1f}%\n\n• Under {r['ou']}: {r['un']:.1f}%\n\nVegas O/U: {r['ou']}")

            st.write("📊 All 4 Market Probabilities (%)")
            st.bar_chart(pd.DataFrame({"Hit %": list(r["bets"].values())}, index=list(r["bets"].keys())), height=190)

            reasons = [f"Power Ratings project {r['at']} {r['ap']:.1f} vs {r['ht']} {r['hp']:.1f} (Vegas implied: {r['av']:.1f} / {r['hv']:.1f})"]
            if r["w"] < 0:
                reasons.append(f"Weather penalty applied ({r['w']:+.1f} pts)")
            if r["ai"] != 0 or r["hi"] != 0:
                reasons.append(f"Injury impact factored ({r['at']} {r['ai']:+.1f}, {r['ht']} {r['hi']:+.1f})")
            st.info("💡 Why This Pick?\n\n" + "\n\n".join(f"• {x}" for x in reasons))

            if st.button("📝 Save Pick to GameLog", use_container_width=True):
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
    st.subheader("Saved Picks & Edges")
    if len(st.session_state.gamelog) > 0:
        st.dataframe(st.session_state.gamelog, use_container_width=True, hide_index=True)
        st.download_button("⬇️ Download CSV", st.session_state.gamelog.to_csv(index=False).encode("utf-8"), f"degen_edge_{datetime.now().strftime('%Y%m%d')}.csv", "text/csv", use_container_width=True)
    else:
        st.info("No picks saved yet. Run a simulation on the Simulate tab and tap Save Pick to GameLog.")

with t_how:
    st.subheader("Quick Start Guide")
    st.write("1. Pick Matchup & Lines: Choose Away/Home teams and enter the sportsbook Home Spread and O/U Total.\n\n2. Auto-Synced Power & Pace: Blends 85% Vegas market efficiency with 15% live TeamRankings power ratings, pace, and red-zone/turnover regression onto discrete NFL key numbers.\n\n3. Confidence Tiers: Tier 1 (56.0%+) Strong edge • Tier 2 (53.5–55.9%) Actionable lean above 52.4% (-110) break-even • Tier 3 (<53.5%) Pass.")
