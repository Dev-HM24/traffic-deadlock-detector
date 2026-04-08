from bankers import bankers_algorithm
import streamlit as st
import time
import random

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="🚦 Traffic Deadlock Detector",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
#  GLOBAL CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&display=swap');

/* ── Root & Body ── */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #0d0d1a !important;
    font-family: 'Share Tech Mono', monospace !important;
    color: #c8d8e8;
}
[data-testid="stAppViewContainer"] > .main {
    background-color: #0d0d1a;
}
[data-testid="block-container"] {
    padding: 1.5rem 2rem;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0d0d1a; }
::-webkit-scrollbar-thumb { background: #00ff88; border-radius: 3px; }

/* ── Buttons ── */
div.stButton > button {
    font-family: 'Share Tech Mono', monospace !important;
    background: transparent;
    border: 2px solid #00ff88;
    color: #00ff88;
    padding: 0.5rem 1.2rem;
    border-radius: 4px;
    font-size: 0.9rem;
    letter-spacing: 1px;
    transition: all 0.2s ease;
    width: 100%;
    text-transform: uppercase;
}
div.stButton > button:hover {
    background: #00ff8822;
    box-shadow: 0 0 18px #00ff8888;
    color: #ffffff;
}
div.stButton > button:active {
    background: #00ff8844;
    transform: scale(0.97);
}

/* ── Slider ── */
[data-testid="stSlider"] > div > div > div {
    background: #00ff88 !important;
}

/* ── Select box ── */
[data-testid="stSelectbox"] > div > div {
    background: #111827 !important;
    border: 1px solid #00e5ff44 !important;
    color: #00e5ff !important;
    font-family: 'Share Tech Mono', monospace !important;
}

/* ── Expander ── */
[data-testid="stExpander"] {
    border: 1px solid #00e5ff33 !important;
    background: #0a0a18 !important;
    border-radius: 6px;
}

/* ── Metrics ── */
[data-testid="stMetric"] {
    background: #0f1626;
    border: 1px solid #00ff8833;
    border-radius: 8px;
    padding: 0.8rem 1rem;
}
[data-testid="stMetricLabel"] {
    font-family: 'Share Tech Mono', monospace !important;
    color: #7a9ab0 !important;
    font-size: 0.75rem !important;
}
[data-testid="stMetricValue"] {
    font-family: 'Orbitron', monospace !important;
    color: #00ff88 !important;
    font-size: 1.4rem !important;
}

/* ── Divider ── */
hr { border-color: #1a2a3a; }

/* ── Animations ── */
@keyframes pulse-red {
    0%, 100% { box-shadow: 0 0 8px #ff2244; }
    50%       { box-shadow: 0 0 28px #ff2244, 0 0 8px #ff0000; }
}
@keyframes pulse-green {
    0%, 100% { box-shadow: 0 0 8px #00ff88; }
    50%       { box-shadow: 0 0 28px #00ff88, 0 0 8px #00cc66; }
}
@keyframes pulse-yellow {
    0%, 100% { box-shadow: 0 0 8px #ffbb00; }
    50%       { box-shadow: 0 0 28px #ffbb00, 0 0 8px #ff9900; }
}
@keyframes blink {
    0%, 100% { opacity: 1; }
    50%       { opacity: 0.2; }
}
@keyframes scanline {
    0%   { top: -10%; }
    100% { top: 110%; }
}
@keyframes slide-in {
    from { opacity: 0; transform: translateY(-12px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes glow-text {
    0%, 100% { text-shadow: 0 0 8px #00ff88; }
    50%       { text-shadow: 0 0 20px #00ff88, 0 0 40px #00ff8888; }
}
@keyframes car-move-right {
    from { transform: translateX(0);   opacity: 1; }
    to   { transform: translateX(120px); opacity: 0; }
}
@keyframes car-move-left {
    from { transform: translateX(0);    opacity: 1; }
    to   { transform: translateX(-120px); opacity: 0; }
}
@keyframes car-move-up {
    from { transform: translateY(0);    opacity: 1; }
    to   { transform: translateY(-120px); opacity: 0; }
}
@keyframes car-move-down {
    from { transform: translateY(0);   opacity: 1; }
    to   { transform: translateY(120px); opacity: 0; }
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  SESSION STATE INIT
# ─────────────────────────────────────────────
def init_state():
    if "simulated" not in st.session_state:
        st.session_state.simulated    = False
    if "resolved"  not in st.session_state:
        st.session_state.resolved     = False
    if "resolving" not in st.session_state:
        st.session_state.resolving    = False
    if "step"      not in st.session_state:
        st.session_state.step         = 0
    if "log"       not in st.session_state:
        st.session_state.log          = []
    if "signals"   not in st.session_state:
        st.session_state.signals      = {"N": "red", "S": "red", "E": "red", "W": "red"}
    if "lanes"     not in st.session_state:
        st.session_state.lanes        = {"N": 0, "S": 0, "E": 0, "W": 0}
    if "cleared"   not in st.session_state:
        st.session_state.cleared      = {"N": False, "S": False, "E": False, "W": False}
    if "led"       not in st.session_state:
        st.session_state.led          = {"N": "⛔ WAIT", "S": "⛔ WAIT", "E": "⛔ WAIT", "W": "⛔ WAIT"}
    if "res_time"  not in st.session_state:
        st.session_state.res_time     = 0.0
    if "algo"      not in st.session_state:
        st.session_state.algo         = "Banker's Algorithm"
    if "n_vehicles" not in st.session_state:
        st.session_state.n_vehicles   = 3
    if "anim_speed" not in st.session_state:
        st.session_state.anim_speed   = "normal"

init_state()

# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────
VEHICLE_EMOJIS = ["🚗", "🚕", "🏍️", "🚙", "🚌"]
DIRECTIONS     = {"N": "↓ GO SOUTH", "S": "↑ GO NORTH", "E": "← GO WEST", "W": "→ GO EAST"}
HOLDS          = {"N": "Seg-NS", "S": "Seg-EW", "E": "Seg-NS", "W": "Seg-EW"}
WAITS          = {"N": "Seg-EW", "S": "Seg-NS", "E": "Seg-EW", "W": "Seg-NS"}

ALGO_ORDER = {
    "Banker's Algorithm":  ["W", "N", "E", "S"],
    "Preemption":          ["S", "W", "N", "E"],
    "Priority Queue":      ["N", "E", "S", "W"],
}

SPEED_MAP = {"slow": 1.4, "normal": 0.75, "fast": 0.3}

def signal_html(color, lane):
    colors = {"red": "#ff2244", "yellow": "#ffbb00", "green": "#00ff88"}
    anim   = {"red": "pulse-red", "yellow": "pulse-yellow", "green": "pulse-green"}
    c = colors[color]
    a = anim[color]
    return f"""
    <div style="display:flex;flex-direction:column;align-items:center;gap:4px;
                background:#0a0a18;border:1px solid {c}44;border-radius:8px;
                padding:6px 10px;min-width:52px;">
      <div style="font-family:'Orbitron',monospace;font-size:0.55rem;
                  color:{c};letter-spacing:2px;opacity:0.8;">{lane}</div>
      <div style="width:22px;height:22px;border-radius:50%;background:{c};
                  animation:{a} 1.2s infinite;"></div>
      <div style="font-size:0.5rem;color:#556677;letter-spacing:1px;">{color.upper()}</div>
    </div>"""

def led_screen(text, active=False):
    border = "#00ff88" if active else "#ffbb0066"
    glow   = "0 0 12px #00ff8888" if active else "none"
    return f"""
    <div style="background:#030c07;border:1.5px solid {border};border-radius:5px;
                padding:5px 10px;font-family:'Share Tech Mono',monospace;
                font-size:0.72rem;color:#00ff88;letter-spacing:2px;
                box-shadow:{glow};text-align:center;min-width:110px;
                position:relative;overflow:hidden;">
      {text}
    </div>"""

def vehicle_row(n, moving=False, direction="right"):
    anim_map = {"right":"car-move-right","left":"car-move-left",
                "up":"car-move-up","down":"car-move-down"}
    anim = f"animation:{anim_map.get(direction,'car-move-right')} 0.8s forwards;" if moving else ""
    emojis = " ".join(random.choices(VEHICLE_EMOJIS, k=n))
    return f"""
    <div style="font-size:1.3rem;{anim}display:inline-block;
                filter:drop-shadow(0 0 4px #ffbb0066);">
      {emojis}
    </div>"""

def lane_card(lane_id, label, signal_color, led_text, n_vehicles, cleared, moving=False):
    move_dir = {"N":"up","S":"down","E":"right","W":"left"}
    bg    = "#0a1a0f" if signal_color == "green" else "#1a0a0f" if signal_color == "red" else "#1a150a"
    border_col = {"red":"#ff224444","yellow":"#ffbb0044","green":"#00ff8866"}[signal_color]
    vehicles_html = "" if cleared else vehicle_row(n_vehicles, moving, move_dir[lane_id])
    return f"""
    <div style="background:{bg};border:1.5px solid {border_col};border-radius:10px;
                padding:12px;text-align:center;min-height:130px;position:relative;
                transition:all 0.4s ease;animation:slide-in 0.4s ease;">
      <div style="font-family:'Orbitron',monospace;font-size:0.65rem;
                  color:#7a9ab0;letter-spacing:3px;margin-bottom:6px;">{label}</div>
      <div style="display:flex;justify-content:center;margin-bottom:8px;">
        {signal_html(signal_color, lane_id)}
      </div>
      <div style="display:flex;justify-content:center;margin-bottom:8px;">
        {led_screen(led_text, signal_color=="green")}
      </div>
      <div style="min-height:28px;display:flex;justify-content:center;align-items:center;">
        {'<span style="color:#00ff88;font-size:0.75rem;letter-spacing:2px;">✓ CLEARED</span>' if cleared else vehicles_html}
      </div>
    </div>"""

# ─────────────────────────────────────────────
#  HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;padding:1rem 0 0.5rem;">
  <div style="font-family:'Orbitron',monospace;font-size:2.2rem;font-weight:900;
              color:#00ff88;letter-spacing:4px;
              text-shadow:0 0 20px #00ff8888,0 0 40px #00ff8844;">
    🚦 TRAFFIC DEADLOCK DETECTOR
  </div>
  <div style="font-family:'Share Tech Mono',monospace;font-size:0.8rem;
              color:#556677;letter-spacing:6px;margin-top:4px;">
    SPOS PBL ◈ OS RESOURCE ALLOCATION SIMULATOR
  </div>
</div>
<hr style="border-color:#00ff8822;margin:0.5rem 0 1rem;">
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  SETTINGS ROW
# ─────────────────────────────────────────────
with st.expander("⚙️  SETTINGS", expanded=False):
    sc1, sc2, sc3 = st.columns(3)
    with sc1:
        st.session_state.n_vehicles = st.slider("Vehicles per lane", 1, 5,
                                                  st.session_state.n_vehicles)
    with sc2:
        algo = st.selectbox("Algorithm", list(ALGO_ORDER.keys()),
                             index=list(ALGO_ORDER.keys()).index(st.session_state.algo))
        st.session_state.algo = algo
    with sc3:
        speed = st.selectbox("Animation Speed", ["slow", "normal", "fast"],
                              index=["slow","normal","fast"].index(st.session_state.anim_speed))
        st.session_state.anim_speed = speed

# ─────────────────────────────────────────────
#  CONTROL BUTTONS
# ─────────────────────────────────────────────
b1, b2, b3 = st.columns(3)
simulate_btn = b1.button("🚦  SIMULATE DEADLOCK")
resolve_btn  = b2.button("▶  RESOLVE DEADLOCK")
reset_btn    = b3.button("🔄  RESET")

if simulate_btn:
    n = st.session_state.n_vehicles
    st.session_state.simulated  = True
    st.session_state.resolved   = False
    st.session_state.resolving  = False
    st.session_state.step       = 0
    st.session_state.log        = []
    st.session_state.res_time   = 0.0
    st.session_state.signals    = {"N":"red","S":"red","E":"red","W":"red"}
    st.session_state.lanes      = {"N":n,"S":n,"E":n,"W":n}
    st.session_state.cleared    = {"N":False,"S":False,"E":False,"W":False}
    st.session_state.led        = {"N":"⛔ WAIT","S":"⛔ WAIT","E":"⛔ WAIT","W":"⛔ WAIT"}

if reset_btn:
    for key in ["simulated","resolved","resolving","step","log","res_time"]:
        del st.session_state[key]
    init_state()
    st.rerun()

# ─────────────────────────────────────────────
#  INTERSECTION + PANELS
# ─────────────────────────────────────────────
st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
left_col, center_col, right_col = st.columns([1.1, 1.8, 1.1])

ss = st.session_state

# ── LEFT: Resolution Engine ──
with left_col:
    st.markdown("""
    <div style="font-family:'Orbitron',monospace;font-size:0.85rem;
                color:#00e5ff;letter-spacing:3px;margin-bottom:10px;
                border-bottom:1px solid #00e5ff33;padding-bottom:6px;">
      ⚙️ RESOLUTION ENGINE
    </div>""", unsafe_allow_html=True)

    if ss.simulated:
        st.markdown(f"""
        <div style="background:#0a1520;border:1px solid #00e5ff33;border-radius:6px;
                    padding:8px 12px;margin-bottom:10px;font-size:0.72rem;
                    color:#00e5ff;letter-spacing:1px;">
          <span style="color:#7a9ab0;">ALGORITHM:</span><br>
          <span style="color:#ffbb00;">{ss.algo}</span>
        </div>""", unsafe_allow_html=True)

        if ss.log:
            st.markdown("""
            <div style="font-size:0.65rem;color:#556677;letter-spacing:2px;
                        margin-bottom:6px;">RESOLUTION LOG</div>""",
                        unsafe_allow_html=True)
            for i, entry in enumerate(ss.log):
                color = "#00ff88" if "✓" in entry else "#ffbb00" if "→" in entry else "#00e5ff"
                st.markdown(f"""
                <div style="background:#080f14;border-left:2px solid {color};
                            padding:5px 8px;margin-bottom:4px;border-radius:0 4px 4px 0;
                            font-size:0.68rem;color:{color};
                            animation:slide-in 0.3s ease;">
                  {entry}
                </div>""", unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="color:#334455;font-size:0.72rem;text-align:center;
                        padding:20px 0;">
              [ AWAITING RESOLUTION ]
            </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="color:#334455;font-size:0.72rem;text-align:center;padding:30px 0;">
          Simulate a deadlock<br>to begin.
        </div>""", unsafe_allow_html=True)

# ── CENTER: Intersection ──
with center_col:
    # Status banner
    if ss.resolved:
        st.markdown("""
        <div style="background:linear-gradient(90deg,#003319,#004d22,#003319);
                    border:2px solid #00ff88;border-radius:8px;padding:10px;
                    text-align:center;margin-bottom:10px;
                    animation:glow-text 2s infinite;
                    font-family:'Orbitron',monospace;font-size:1rem;
                    color:#00ff88;letter-spacing:3px;">
          ✅ DEADLOCK RESOLVED
        </div>""", unsafe_allow_html=True)
    elif ss.resolving:
        st.markdown("""
        <div style="background:linear-gradient(90deg,#1a1200,#2a1c00,#1a1200);
                    border:2px solid #ffbb00;border-radius:8px;padding:10px;
                    text-align:center;margin-bottom:10px;
                    animation:pulse-yellow 1s infinite;
                    font-family:'Orbitron',monospace;font-size:1rem;
                    color:#ffbb00;letter-spacing:3px;">
          ⚡ ANALYZING DEADLOCK...
        </div>""", unsafe_allow_html=True)
    elif ss.simulated:
        st.markdown("""
        <div style="background:linear-gradient(90deg,#1a0005,#2a0008,#1a0005);
                    border:2px solid #ff2244;border-radius:8px;padding:10px;
                    text-align:center;margin-bottom:10px;
                    animation:pulse-red 1s infinite;
                    font-family:'Orbitron',monospace;font-size:1rem;
                    color:#ff2244;letter-spacing:3px;">
          🔴 DEADLOCK DETECTED
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="background:#0a0a18;border:1px solid #1a2a3a;border-radius:8px;
                    padding:10px;text-align:center;margin-bottom:10px;
                    font-family:'Orbitron',monospace;font-size:0.9rem;
                    color:#334455;letter-spacing:3px;">
          ── SYSTEM IDLE ──
        </div>""", unsafe_allow_html=True)

    # North lane
    north_ph = st.empty()
    north_ph.markdown(
        lane_card("N","◈ NORTH",
                  ss.signals["N"], ss.led["N"],
                  ss.lanes["N"], ss.cleared["N"]),
        unsafe_allow_html=True)

    # Middle row: West + Road art + East
    mw, mc, me = st.columns([1, 1.4, 1])
    west_ph = mw.empty()
    west_ph.markdown(
        lane_card("W","◈ WEST",
                  ss.signals["W"], ss.led["W"],
                  ss.lanes["W"], ss.cleared["W"]),
        unsafe_allow_html=True)

    # Road intersection art
    mc.markdown("""
    <div style="
      background:#111827;
      border:2px solid #1a2a3a;
      border-radius:10px;
      height:130px;
      display:flex;
      align-items:center;
      justify-content:center;
      position:relative;
      overflow:hidden;">
      <!-- horizontal road -->
      <div style="position:absolute;top:50%;left:0;right:0;height:28px;
                  background:#1e2a1e;transform:translateY(-50%);
                  border-top:2px dashed #334433;border-bottom:2px dashed #334433;"></div>
      <!-- vertical road -->
      <div style="position:absolute;left:50%;top:0;bottom:0;width:28px;
                  background:#1e2a1e;transform:translateX(-50%);
                  border-left:2px dashed #334433;border-right:2px dashed #334433;"></div>
      <!-- center dot -->
      <div style="width:18px;height:18px;border-radius:50%;
                  background:#00ff88;position:relative;z-index:2;
                  box-shadow:0 0 20px #00ff88,0 0 40px #00ff8844;"></div>
    </div>
    """, unsafe_allow_html=True)

    east_ph = me.empty()
    east_ph.markdown(
        lane_card("E","◈ EAST",
                  ss.signals["E"], ss.led["E"],
                  ss.lanes["E"], ss.cleared["E"]),
        unsafe_allow_html=True)

    # South lane
    south_ph = st.empty()
    south_ph.markdown(
        lane_card("S","◈ SOUTH",
                  ss.signals["S"], ss.led["S"],
                  ss.lanes["S"], ss.cleared["S"]),
        unsafe_allow_html=True)

# ── RIGHT: Deadlock Info ──
with right_col:
    st.markdown("""
    <div style="font-family:'Orbitron',monospace;font-size:0.85rem;
                color:#ff4466;letter-spacing:3px;margin-bottom:10px;
                border-bottom:1px solid #ff224433;padding-bottom:6px;">
      🔴 DEADLOCK PANEL
    </div>""", unsafe_allow_html=True)

    if ss.simulated:
        # Circular waits
        pairs = [("N","S"),("E","W")]
        for a, b in pairs:
            st.markdown(f"""
            <div style="background:#1a0a0f;border:1px solid #ff224444;
                        border-radius:6px;padding:7px 10px;margin-bottom:6px;
                        font-size:0.68rem;color:#ff6688;letter-spacing:1px;
                        animation:blink 2s infinite;">
              Lane {a} ↔ Lane {b} — Circular Wait
            </div>""", unsafe_allow_html=True)

        # Vehicle counts
        st.markdown("""
        <div style="font-size:0.65rem;color:#556677;letter-spacing:2px;
                    margin:10px 0 6px;">VEHICLE COUNT</div>""",
                    unsafe_allow_html=True)
        for lane_id, label in [("N","NORTH"),("S","SOUTH"),("E","EAST"),("W","WEST")]:
            n = ss.lanes[lane_id]
            color = "#00ff88" if ss.cleared[lane_id] else "#ffbb00" if n > 0 else "#334455"
            bar_w = int((n / 5) * 80)
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:6px;margin-bottom:5px;">
              <span style="font-size:0.65rem;color:#7a9ab0;width:45px;">{label[:4]}</span>
              <div style="background:#0a0a18;border:1px solid #1a2a3a;
                          border-radius:3px;height:10px;flex:1;overflow:hidden;">
                <div style="background:{color};height:100%;width:{bar_w}%;
                            transition:width 0.5s ease;
                            box-shadow:0 0 8px {color}88;"></div>
              </div>
              <span style="font-size:0.65rem;color:{color};width:12px;">{n}</span>
            </div>""", unsafe_allow_html=True)

        # Resource table
        st.markdown("""
        <div style="font-size:0.65rem;color:#556677;letter-spacing:2px;
                    margin:10px 0 6px;">RESOURCE TABLE</div>""",
                    unsafe_allow_html=True)
        table_rows = ""
        for lane_id in ["N","S","E","W"]:
            holds = HOLDS[lane_id]
            waits = WAITS[lane_id]
            cleared_txt = "✓ FREE" if ss.cleared[lane_id] else f"→ {waits}"
            color = "#00ff88" if ss.cleared[lane_id] else "#ff6688"
            table_rows += f"""
            <tr>
              <td style="color:#7a9ab0;padding:3px 6px;">{lane_id}</td>
              <td style="color:#ffbb00;padding:3px 6px;">{holds}</td>
              <td style="color:{color};padding:3px 6px;">{cleared_txt}</td>
            </tr>"""
        st.markdown(f"""
        <table style="width:100%;border-collapse:collapse;font-size:0.65rem;
                      font-family:'Share Tech Mono',monospace;
                      background:#0a0a18;border:1px solid #1a2a3a;border-radius:6px;
                      overflow:hidden;">
          <tr style="background:#111827;color:#556677;letter-spacing:1px;">
            <th style="padding:4px 6px;text-align:left;">LANE</th>
            <th style="padding:4px 6px;text-align:left;">HOLDS</th>
            <th style="padding:4px 6px;text-align:left;">WAITING</th>
          </tr>
          {table_rows}
        </table>""", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="color:#334455;font-size:0.72rem;text-align:center;padding:30px 0;">
          No deadlock data.<br>Simulate first.
        </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  STATS BAR
# ─────────────────────────────────────────────
st.markdown("<hr style='border-color:#1a2a3a;margin:1rem 0 0.5rem'>",
            unsafe_allow_html=True)
m1, m2, m3, m4 = st.columns(4)
total_v  = sum(ss.lanes.values()) if ss.simulated else 0
deadlocked = sum(1 for v in ss.lanes.values() if v > 0) if ss.simulated and not ss.resolved else 0
m1.metric("Total Vehicles",  str(total_v))
m2.metric("Lanes Deadlocked", f"{deadlocked}/4")
m3.metric("Resolution Time",  f"{ss.res_time:.1f}s")
m4.metric("Algorithm",        ss.algo.split()[0])

# ─────────────────────────────────────────────
#  RESOLVE ANIMATION (runs on button click)
# ─────────────────────────────────────────────
placeholders = {
    "N": north_ph, "S": south_ph, "E": east_ph, "W": west_ph
}

if resolve_btn and ss.simulated and not ss.resolved:
    order = ALGO_ORDER[ss.algo]
    delay = SPEED_MAP[ss.anim_speed]
    start_time = time.time()

    ss.resolving = True
    ss.log = []

    # Step 0: Analyzing
    ss.log.append("🔍 Scanning resource graph...")
    for lane_id in ["N","S","E","W"]:
        ss.signals[lane_id] = "yellow"
        ss.led[lane_id]     = "⚡ ANALYZING"
        placeholders[lane_id].markdown(
            lane_card(lane_id, f"◈ {['NORTH','SOUTH','EAST','WEST'][['N','S','E','W'].index(lane_id)]}",
                      "yellow", "⚡ ANALYZING", ss.lanes[lane_id], False),
            unsafe_allow_html=True)
    time.sleep(delay * 1.2)

    ss.log.append("⚙️  Applying " + ss.algo + "...")
    time.sleep(delay)

    # Step by step resolution
    label_map = {"N":"NORTH","S":"SOUTH","E":"EAST","W":"WEST"}
    for i, lane_id in enumerate(order):
        step_num = i + 1
        next_lane = order[(i + 1) % len(order)]

        ss.log.append(f"Step {step_num}: Release Lane {lane_id} → Allow Lane {next_lane}")

        # Animate: moving cars out
        ss.signals[lane_id]  = "green"
        ss.led[lane_id]      = DIRECTIONS[lane_id]
        placeholders[lane_id].markdown(
            lane_card(lane_id, f"◈ {label_map[lane_id]}",
                      "green", DIRECTIONS[lane_id],
                      ss.lanes[lane_id], False, moving=True),
            unsafe_allow_html=True)
        time.sleep(delay * 0.8)

        # Clear lane
        ss.cleared[lane_id]  = True
        ss.lanes[lane_id]    = 0
        ss.log.append(f"  ✓ Lane {lane_id} cleared — {ss.lanes[lane_id]} vehicles departed")
        placeholders[lane_id].markdown(
            lane_card(lane_id, f"◈ {label_map[lane_id]}",
                      "green", "✓ CLEAR", 0, True),
            unsafe_allow_html=True)
        time.sleep(delay)

    ss.res_time  = round(time.time() - start_time, 1)
    ss.resolving = False
    ss.resolved  = True
    ss.log.append(f"✅ All lanes cleared in {ss.res_time}s")
    st.rerun()