import streamlit as st

# --- PAGE CONFIG ---
st.set_page_config(page_title="MotoPrice Elite", page_icon="🏍️", layout="wide")

# --- CUSTOM CSS (Matching image_a244a1.png and image_a24464.png) ---
st.markdown("""
    <style>
    /* Main background */
    .stApp {
        background-color: #050505;
        color: #ffffff;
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
    /* Hero Section Styling */
    .hero-container {
        text-align: center;
        padding: 100px 20px;
        background: radial-gradient(circle at center, #00332c 0%, #050505 70%);
    }

    .hero-title {
        font-size: 80px !important;
        font-weight: 800;
        line-height: 1.1;
        margin-bottom: 10px;
    }

    .highlight {
        color: #00c2a0;
    }

    .hero-subtitle {
        font-size: 20px;
        color: #a1a1a1;
        max-width: 700px;
        margin: 0 auto 40px auto;
    }

    /* Button Styling */
    .stButton > button {
        background-color: #00c2a0 !important;
        color: #000000 !important;
        font-weight: bold !important;
        border-radius: 8px !important;
        border: none !important;
        padding: 12px 24px !important;
    }

    .watch-demo-btn {
        display: inline-block;
        padding: 12px 24px;
        border: 1px solid #333;
        border-radius: 8px;
        color: white;
        text-decoration: none;
        font-weight: bold;
        margin-left: 10px;
    }

    /* Stats Section */
    .stats-container {
        display: flex;
        justify-content: center;
        gap: 80px;
        margin-top: 60px;
    }

    .stat-box {
        text-align: center;
    }

    .stat-number {
        font-size: 32px;
        font-weight: bold;
        color: #00c2a0;
    }

    .stat-label {
        font-size: 14px;
        color: #888;
    }

    /* Feature Cards (Matching image_a24427.png) */
    .card {
        background-color: #0a0a0a;
        border: 1px solid #1a1a1a;
        border-radius: 16px;
        padding: 30px;
        height: 250px;
        margin-bottom: 20px;
        transition: border 0.3s ease;
    }
    
    .card:hover {
        border-color: #00c2a0;
    }

    .icon-box {
        background-color: #002620;
        width: 45px;
        height: 45px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 20px;
        color: #00c2a0;
    }

    .card-title {
        font-size: 22px;
        font-weight: bold;
        margin-bottom: 10px;
    }

    .card-text {
        color: #888;
        font-size: 15px;
    }

    .learn-more {
        color: #00c2a0;
        text-decoration: none;
        font-size: 14px;
        margin-top: 15px;
        display: block;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HERO SECTION ---
st.markdown(f"""
    <div class="hero-container">
        <div style="display: flex; justify-content: center; align-items: center; gap: 10px; margin-bottom: 30px;">
            <div style="background: #002620; padding: 8px; border-radius: 8px; color: #00c2a0; font-size: 24px;">🏍️</div>
            <span style="font-weight: bold; font-size: 20px;">MotoPrice<span style="color: #00c2a0;">Elite</span></span>
        </div>
        <h1 class="hero-title">Smart Bike<br><span class="highlight">Price</span> Intelligence</h1>
        <p class="hero-subtitle">Compare motorcycle prices across cities, analyze RTO & insurance costs, and discover the best deals with our AI-powered insights platform.</p>
    </div>
""", unsafe_allow_html=True)

col1, col2, col3, col4, col5 = st.columns([2, 1, 1, 1, 2])


# --- STATS ---
st.markdown("""
    <div class="stats-container">
        <div class="stat-box"><div class="stat-number">50+</div><div class="stat-label">Cities</div></div>
        <div class="stat-box"><div class="stat-number">200+</div><div class="stat-label">Bike Models</div></div>
        <div class="stat-box"><div class="stat-number">10K+</div><div class="stat-label">Users</div></div>
    </div>
    <div style="text-align: center; margin-top: 100px; margin-bottom: 50px;">
        <span style="background: #111; padding: 5px 15px; border-radius: 20px; font-size: 12px; color: #888; border: 1px solid #222;">✨ Powerful Features</span>
        <h2 style="font-size: 45px; margin-top: 20px;">Everything You Need to Save</h2>
        <p style="color: #888;">Make informed decisions with our comprehensive suite of tools designed for smart bike buyers.</p>
    </div>
""", unsafe_allow_html=True)

# --- FEATURE GRID (image_a24427.png) ---
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.markdown("""
        <div class="card">
            <div class="icon-box">📍</div>
            <div class="card-title">Compare Across Cities</div>
            <div class="card-text">Instantly compare bike prices across 50+ cities to find regional variations and the best deals.</div>
            
        </div>
    """, unsafe_allow_html=True)

with row1_col2:
    st.markdown("""
        <div class="card">
            <div class="icon-box">📊</div>
            <div class="card-title">RTO & Insurance Analysis</div>
            <div class="card-text">Get detailed breakdowns of registration costs, road tax, and insurance premiums for any bike.</div>
           
        </div>
    """, unsafe_allow_html=True)

row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    st.markdown("""
        <div class="card">
            <div class="icon-box">📄</div>
            <div class="card-title">Find Cheapest City</div>
            <div class="card-text">Our algorithm identifies the most affordable city to purchase your dream motorcycle.</div>
            
        </div>
    """, unsafe_allow_html=True)

with row2_col2:
    st.markdown("""
        <div class="card">
            <div class="icon-box">🤖</div>
            <div class="card-title">AI-Powered Assistant</div>
            <div class="card-text">Get personalized insights, recommendations, and answers from our intelligent AI assistant.</div>
           
        </div>
    """, unsafe_allow_html=True)

# --- EXPLORE SECTION (image_a243ec.png) ---
st.markdown("""
    <div style="background: linear-gradient(145deg, #0a0a0a, #050505); border: 1px solid #1a1a1a; border-radius: 24px; padding: 40px; margin-top: 80px; text-align: center;">
        <h3>Ready to explore?</h3>
        <p style="color: #888; max-width: 600px; margin: 0 auto 30px auto;">Use the sidebar navigation to access all features including city comparison, RTO calculator, cheapest city finder, and our AI assistant.</p>
        <div style="display: flex; justify-content: center; gap: 15px; flex-wrap: wrap;">
            <div style="background: #111; padding: 15px 25px; border-radius: 12px; border: 1px solid #222; font-size: 14px;">🏢 City Compare</div>
            <div style="background: #111; padding: 15px 25px; border-radius: 12px; border: 1px solid #222; font-size: 14px;">📋 RTO Analysis</div>
            <div style="background: #111; padding: 15px 25px; border-radius: 12px; border: 1px solid #222; font-size: 14px;">💰 Cheapest City</div>
            <div style="background: #111; padding: 15px 25px; border-radius: 12px; border: 1px solid #222; font-size: 14px;">🤖 AI Assistant</div>
        </div>
    </div>
    <div style="text-align: center; color: #555; font-size: 12px; margin-top: 50px; padding-bottom: 50px;">
        © 2026 MotoPrice Elite. Built for smart bike buyers.
    </div>
""", unsafe_allow_html=True)

