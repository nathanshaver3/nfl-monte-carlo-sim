import streamlit as st
import numpy as np
import pandas as pd
import requests
from io import StringIO
from datetime import datetime

st.set_page_config(page_title="Degen Edge Sim", page_icon="🏈", layout="centered")

TEAMS = ["Arizona","Atlanta","Baltimore","Buffalo","Carolina","Chicago","Cincinnati","Cleveland","Dallas","Denver","Detroit","Green Bay","Houston","Indianapolis","Jacksonville","Kansas City","Las Vegas","LA Chargers","LA Rams","Miami","Minnesota","New England","New Orleans","NY Giants","NY Jets","Philadelphia","Pittsburgh","San Francisco","Seattle","Tampa Bay","Tennessee","Washington"]
S_UP = np.array([0,2,3,6,7,9,10,12,13,14,16,17,19,20,21,23,24,26,27,28,30,31,33,34,35,37,38,41,42,45,48,51,999], dtype=float)
S_VAL = np.array([0,2,3,6,7,9,10,12,13,14,16,17,19,20,21,23,24,26,27,28,30,31,33,34,35,37,38,41,42,45,48,51,55])

def map_score(x):
    return S_VAL[np.clip(np.searchsorted(S_UP, x, side="left"), 0, len(S_VAL) - 1)]

@st.cache_data(ttl=21600, show_spinner=False)
def load_tr():
    urls = {
        "off": "https://teamrankings.com",
        "def": "https://teamrankings.com",
        "pace": "https://teamrankings.com",
        "rz": "https://teamrankings.com",
        "to": "https://teamrankings.com"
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
            ap = ((0.5*o.loc[away,"S"] + 0.3*o.loc[away,"A"] + 0.2*o.loc[away,"L3"]) + (0.5*d.loc[home,"S"] + 0.3*d.loc[home,"H"] + 0.2*d.loc[home,"L3"])) / 2.0
            hp = ((0.5*o.loc[home,"S"] + 0.3*o.loc[home,"H"] + 0.2*o.loc[home,"L3"]) + (0.5*d.loc[away,"S"] + 0.3*d.loc[away,"A"] + 0.2*d.loc[away,"L3"])) / 2.0
            asd = round(float(np.clip(8.8 + 0.25*abs(o.loc[away,"L3"] - o.loc[away,"S"]) + 0.05*ap, 8.2, 12.5)), 1)
            hsd = round(float(np.clip(8.8 + 0.25*abs(o.loc[home,"L3"] - o.loc[home,"S"]) + 0.05*hp, 8.2, 12.5)), 1)
    if tr.get("pace") is not None and away in tr["pace"].index and home in tr["pace"].index:
        p = tr["pace"]
        pdlt = round(float(((p.loc[away,"S"] + p.loc[home,"S"]) / 2.0) - p["S"].mean()), 2)
    if tr.get("rz") is not None and tr.get("to") is not None:
        rz, to = tr["rz"], tr["to"]
        if away in rz.index and home in rz.index and away in to.index and home in to.index:
            ra = ((0.565 - rz.loc[away,"S"]/100.0)*3.5) + (-to.loc[away,"S"]*0.75)
            rh = ((0.565 - rz.loc[home,"S"]/100.0)*3.5) + (-to.loc[home,"S"]*0.75)
    return ok, round(ap, 1), round(hp, 1), asd, hsd, pdlt, round(ra, 2), round(rh, 2)

st.session_state.setdefault("gamelog", pd.DataFrame(columns=["Date","Matchup","Vegas Spread","Sim Spread","Spread Edge","Vegas Total","Sim Total","Total Edge","Away Win %","Home Win %","Away Cover %","Home Cover %","Over %","Under %","Best Play","Confidence Tier","Hit Prob %"]))
st.session_state.setdefault("res", None)

c_t, c_s, c_r = st.columns([3.5, 1.2, 1])
c_t.title("🏈 Degen Edge Sim")
if c_s.button("📡 Sync", use_container_width=True):
    st.cache_data.clear()
    st.rerun()
if c_r.button("🔄 Reset", use_container_width=True):
    st.session_state.res = None
    st.rerun()

with st.spinner("Syncing TeamRankings..."):
    tr = load_tr()

c1, c2 = st.columns(2)
away_t = c1.selectbox("Away Team", TEAMS, index=15)
home_t = c2.selectbox("Home Team", TEAMS, index=18)
ok, a_pwr, h_pwr, a_sd, h_sd, pace_d, reg_a, reg_h = get_metrics(tr, away_t, home_t)

c3, c4 = st.columns(2)
h_sprd = c3.number_input("Home Spread", value=-3.0, step=0.5, format="%.1f")
ou_tot = c4.number_input("O/U Total", value=47.5, step=0.5, format="%.1f")
a_sprd = -h_sprd
a_veg, h_veg = (ou_tot/2.0) - (a_sprd/2.0), (ou_tot/2.0) - (h_sprd/2.0)

if ok:
    st.success(f"**Live Stats Active (85/15):** {away_t} Pwr `{a_pwr}` (SD `{a_sd}`) | {home_t} Pwr `{h_pwr}` (SD `{h_sd}`) | Pace `{pace_d:+.2f}s`")
else:
    st.warning("Live feed unavailable — using Vegas baseline.")
    a_pwr, h_pwr = a_veg, h_veg

w1, w2 = st.columns(2)
w_map = {0.0:"Dome/Calm (0.0)", -1.0:"12-15 mph (-1.0)", -2.5:"16-20 mph (-2.5)", -4.5:"20+ mph/Snow (-4.5)"}
wind = w1.selectbox("Wind (B28)", list(w_map.keys()), format_func=lambda x: w_map[x])
s_map = {0.20:"Normal (+0.20)", 0.35:"Shootout (+0.35)", -0.15:"Run Heavy (-0.15)", -0.25:"Blowout (-0.25)"}
corr = w2.selectbox("Script (B29)", list(s_map.keys()), format_func=lambda x: s_map[x])

i_map = {0.0:"Healthy (0.0)", -1.5:"Priced QB Out (-1.5)", -3.0:"Key Cluster (-3.0)", -4.5:"Late QB Scratch (-4.5)", 1.5:"Starter Back (+1.5)"}
i1, i2 = st.columns(2)
a_inj = i1.selectbox(f"{away_t} Inj (B44)", list(i_map.keys()), format_func=lambda x: i_map[x])
h_inj = i2.selectbox(f"{home_t} Inj (B45)", list(i_map.keys()), format_func=lambda x: i_map[x])
qb_var = st.checkbox("Backup QB Variance (+1.5 SD, B46)", False)

with st.expander("🛠️ Advanced Overrides (Locked at 0.85)"):
    vw = st.slider("Vegas Weight (B10)", 0.0, 1.0, 0.85, 0.05)
    o1, o2 = st.columns(2)
    a_pwr = o1.number_input(f"{away_t} Power", value=float(a_pwr), step=0.5)
    a_sd = o1.number_input(f"{away_t} SD", value=float(a_sd), step=0.1)
    h_pwr = o2.number_input(f"{home_t} Power", value=float(h_pwr), step=0.5)
    h_sd = o2.number_input(f"{home_t} SD", value=float(h_sd), step=0.1)
    pace_d = st.number_input("Pace Delta", value=float(pace_d), step=0.1)

if st.button("🚀 Run 10,000 Simulations", type="primary", use_container_width=True):
    rng = np.random.default_rng()
    am = max(3.0, vw*a_veg + (1-vw)*a_pwr - pace_d*0.225 + wind/2.0 + reg_a + a_inj)
    hm = max(3.0, vw*h_veg + (1-vw)*h_pwr - pace_d*0.225 + wind/2.0 + reg_h + h_inj)
    sdb = 1.5 if qb_var else 0.0
    z1, z2 = rng.standard_normal(10000), rng.standard_normal(10000)
    sa = map_score(np.maximum(0.0, am + (corr*z1 + np.sqrt(max(0.0, 1-corr**2))*z2)*(a_sd+sdb)))
    sh = map_score(np.maximum(0.0, hm + z1*(h_sd+sdb)))
    mg, tot = sh - sa, sa + sh
    hc, ac = np.sum((mg + h_sprd) > 0), np.sum((mg + h_sprd) < 0)
    ov, un = np.sum(tot > ou_tot), np.sum(tot < ou_tot)
    h_cov, a_cov = hc/max(1, hc+ac)*100, ac/max(1, hc+ac)*100
    ov_p, un_p = ov/max(1, ov+un)*100, un/max(1, ov+un)*100
    pa, ph = float(np.mean(sa)), float(np.mean(sh))
    bets = {f"{away_t} {a_sprd:+.1f}": a_cov, f"{home_t} {h_sprd:+.1f}": h_cov, f"Over {ou_tot}": ov_p, f"Under {ou_tot}": un_p}
    bb = max(bets, key=bets.get)
    bp = bets[bb]
    tr_lbl = "Tier 1 (56%+)" if bp >= 56.0 else ("Tier 2 (53.5-55.9%)" if bp >= 53.5 else "Tier 3 (<53.5%)")
    st.session_state.res = {"at":away_t,"ht":home_t,"as":a_sprd,"hs":h_sprd,"ou":ou_tot,"pa":pa,"ph":ph,"ps":pa-ph,"pt":pa+ph,"aw":np.mean(sa>sh)*100,"hw":np.mean(sh>sa)*100,"ac":a_cov,"hc":h_cov,"ov":ov_p,"un":un_p,"bb":bb,"bp":bp,"tr":tr_lbl}

if st.session_state.res:
    r = st.session_state.res
    m1, m2, m3 = st.columns(3)
    m1.metric("Proj Score", f"{r['pa']:.1f} - {r['ph']:.1f}")
    m2.metric("Model Spread", f"{r['ps']:+.1f}", delta=f"{r['ps']-r['hs']:+.1f} edge", delta_color="off")
    m3.metric("Model Total", f"{r['pt']:.1f}", delta=f"{r['pt']-r['ou']:+.1f} edge", delta_color="off")
    st.write(f"**Win %:** {r['at']} **{r['aw']:.1f}%** | {r['ht']} **{r['hw']:.1f}%**")
    b1, b2 = st.columns(2)
    b1.info(f"**ATS Cover %**\n\n• {r['at']} ({r['as']:+.1f}): **{r['ac']:.1f}%**\n\n• {r['ht']} ({r['hs']:+.1f}): **{r['hc']:.1f}%**")
    b2.info(f"**Total %**\n\n• Over {r['ou']}: **{r['ov']:.1f}%**\n\n• Under {r['ou']}: **{r['un']:.1f}%**")
    st.markdown(f"### 🎯 Top Pick: **{r['bb']}** — **{r['bp']:.1f}%** (`{r['tr']}`)")
    st.progress(min(1.0, max(0.0, r['bp']/100.0)))
    st.caption("Break-even: 52.4% | Tier 2: 53.5% | Tier 1: 56.0%")
    if st.button("📝 Log Game", use_container_width=True):
        row = pd.DataFrame([{"Date":datetime.now().strftime("%Y-%m-%d %H:%M"),"Matchup":f"{r['at']} @ {r['ht']}","Vegas Spread":r["hs"],"Sim Spread":round(r["ps"],1),"Spread Edge":round(r["ps"]-r["hs"],1),"Vegas Total":r["ou"],"Sim Total":round(r["pt"],1),"Total Edge":round(r["pt"]-r["ou"],1),"Away Win %":round(r["aw"],1),"Home Win %":round(r["hw"],1),"Away Cover %":round(r["ac"],1),"Home Cover %":round(r["hc"],1),"Over %":round(r["ov"],1),"Under %":round(r["un"],1),"Best Play":r["bb"],"Confidence Tier":r["tr"],"Hit Prob %":round(r["bp"],1)}])
        st.session_state.gamelog = pd.concat([st.session_state.gamelog, row], ignore_index=True)
        st.success("Logged!")

st.subheader("📒 GameLog")
if len(st.session_state.gamelog) > 0:
    st.dataframe(st.session_state.gamelog, use_container_width=True)
    st.download_button("⬇️ Download CSV", st.session_state.gamelog.to_csv(index=False).encode("utf-8"), "nfl_gamelog.csv", "text/csv", use_container_width=True)
