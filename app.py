import streamlit as st

st.set_page_config(
    page_title="MotoPrice Elite AI",
    page_icon="🏍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Futuristic Dark UI Styling ───────────────────────────────
st.markdown("""
<style>
/* Global App */
[data-testid="stAppViewContainer"] {
    background: radial-gradient(circle at top left, #0f172a 0%, #020617 45%, #000000 100%);
    color: #ffffff;
    font-family: 'Segoe UI', sans-serif;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020617 10%, #0f172a 300%);
    border-right: 1px solid rgba(0, 255, 200, 0.15);
    font-size: 18px; /* increases general font size */
}

/* FORCE sidebar font increase */
section[data-testid="stSidebar"] * {
    font-size: 40px !important;
}

/* Specific elements (strong override) */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] div {
    font-size: 40px !important;
}
/* Header Container */
.hero-box {
    background: linear-gradient(135deg, rgba(0,255,200,0.08), rgba(0,140,255,0.06));
    border: 1px solid rgba(0,255,200,0.18);
    border-radius: 22px;
    padding: 30px;
    margin-top: 10px;
    margin-bottom: 25px;
    box-shadow: 0 0 25px rgba(0,255,200,0.08);
    backdrop-filter: blur(12px);
}

/* Title */
.hero-title {
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 8px;
    color: #ffffff;
    letter-spacing: 0.5px;
}

/* Subtitle */
.hero-subtitle {
    font-size: 18px;
    color: #94a3b8;
    margin-bottom: 0;
}

/* Accent Text */
.neon {
    color: #00ffd0;
    text-shadow: 0 0 8px rgba(0,255,208,0.4);
}

/* Cards */
.glass-card {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 22px;
    box-shadow: 0 0 20px rgba(0,0,0,0.25);
    backdrop-filter: blur(10px);
    transition: all 0.3s ease;
}

.glass-card:hover {
    transform: translateY(-4px);
    border: 1px solid rgba(0,255,200,0.25);
    box-shadow: 0 0 22px rgba(0,255,200,0.08);
}

/* Card Text */
.card-title {
    font-size: 14px;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 10px;
}

.card-value {
    font-size: 28px;
    font-weight: 700;
    color: #ffffff;
}

.card-sub {
    font-size: 13px;
    color: #00ffd0;
    margin-top: 6px;
}

/* Buttons */
.stButton > button {
    width: 100%;
    border-radius: 14px;
    border: 1px solid rgba(0,255,200,0.25);
    background: linear-gradient(135deg, #00ffd0, #008cff);
    color: black;
    font-weight: 700;
    padding: 0.65rem 1rem;
    transition: 0.3s ease;
}

.stButton > button:hover {
    transform: scale(1.02);
    box-shadow: 0 0 18px rgba(0,255,200,0.35);
}

/* Inputs */
.stTextInput input, .stSelectbox div[data-baseweb="select"] {
    background-color: rgba(255,255,255,0.04) !important;
    color: white !important;
    border-radius: 12px !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
}

/* Divider Glow */
.glow-line {
    height: 1px;
    width: 100%;
    background: linear-gradient(90deg, transparent, rgba(0,255,200,0.4), transparent);
    margin: 20px 0;
}

/* Footer */
.footer-text {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    margin-top: 35px;
}
</style>
""", unsafe_allow_html=True)

# ── Hero Section ─────────────────────────────────────────────
st.markdown("""
<div class="hero-box">
    <div class="hero-title">🚀 MotoPrice <span class="neon">Elite AI</span></div>
    <div class="hero-subtitle">Smart Bike Price Intelligence System with futuristic insights, premium analytics, and AI-powered pricing.</div>
</div>
""", unsafe_allow_html=True)

# ── Sample Premium Dashboard Cards ───────────────────────────
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="glass-card">
        <div class="card-title">Live Market Value</div>
        <div class="card-value">₹1,84,500</div>
        <div class="card-sub">+2.4% this week</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="glass-card">
        <div class="card-title">Best Buying City</div>
        <div class="card-value">Pune</div>
        <div class="card-sub">Save up to ₹12,400</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="glass-card">
        <div class="card-title">AI Recommendation</div>
        <div class="card-value">Buy Now</div>
        <div class="card-sub">Low tax window active</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="glow-line"></div>', unsafe_allow_html=True)

# ── Footer ───────────────────────────────────────────────────
st.markdown("""
<div class="footer-text">
    MotoPrice Elite AI • Futuristic Smart Pricing Engine • Premium Dark Interface
</div>
""", unsafe_allow_html=True)