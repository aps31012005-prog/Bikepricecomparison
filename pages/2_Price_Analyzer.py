import streamlit as st
import plotly.express as px
import pandas as pd
import plotly.graph_objects as go
from data.bike_data import bike_data
from data.city_data import cities_rto
from utils.calculations import calculate_onroad_price
from utils.helpers import find_cheapest_city

# --- PAGE CONFIG ---
st.set_page_config(page_title="Price Analyzer | MotoPrice Elite", layout="wide")

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    .stApp {
        background-color: #050505;
        color: #ffffff;
    }
    
    /* Header Styling */
    .main-title {
        font-size: 48px;
        font-weight: 800;
        margin-bottom: 0px;
    }
    .highlight { color: #00c2a0; }
    .subtitle { color: #888; margin-bottom: 40px; }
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
    /* Card Styling */
    .metric-card {
        background-color: #0a0a0a;
        border: 1px solid #1a1a1a;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 15px;
    }
    
    .total-card {
        border: 1px solid #00c2a0;
        box-shadow: 0px 0px 15px rgba(0, 194, 160, 0.2);
    }

    .label { font-size: 14px; color: #888; margin-bottom: 10px; display: flex; align-items: center; gap: 8px; }
    .value { font-size: 28px; font-weight: bold; }
    .total-value { color: #00c2a0; }

    /* Best Price Card */
    .savings-card {
        background: linear-gradient(90deg, #001a16 0%, #050505 100%);
        border: 1px solid #004d40;
        border-radius: 16px;
        padding: 25px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-top: 30px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.markdown('<h1 class="main-title"><span class="highlight">Price</span> Analyzer</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Compare on-road prices across cities</p>', unsafe_allow_html=True)

# --- SELECTION ROW ---
col_a, col_b, col_c, col_d = st.columns(4)

with col_a:
    brand = st.selectbox("Brand", list(bike_data.keys()), index=0)
with col_b:
    model = st.selectbox("Model", list(bike_data[brand].keys()), index=0)
with col_c:
    variant = st.selectbox("Variant", list(bike_data[brand][model].keys()), index=0)
with col_d:
    city = st.selectbox("City", list(cities_rto.keys()), index=0)

# --- CALCULATION LOGIC ---
ex_price = bike_data[brand][model][variant]
rate = cities_rto[city]
result = calculate_onroad_price(ex_price, rate)

# Calculate Savings Data EARLY to avoid NameError below
best_city, all_results = find_cheapest_city(ex_price, cities_rto)

# Handle potential dictionary vs integer return from helper
if isinstance(all_results, dict) and best_city in all_results:
    best_price = all_results[best_city].get('total', 0) if isinstance(all_results[best_city], dict) else all_results[best_city]
else:
    best_price = all_results 

# --- METRICS ROW ---
m_col1, m_col2, m_col3, m_col4 = st.columns(4)

with m_col1:
    st.markdown(f'<div class="metric-card"><div class="label">🏍️ Ex-Showroom</div><div class="value">₹{ex_price:,}</div></div>', unsafe_allow_html=True)
with m_col2:
    st.markdown(f'<div class="metric-card"><div class="label">📍 RTO</div><div class="value">₹{result["rto"]:,}</div></div>', unsafe_allow_html=True)
with m_col3:
    st.markdown(f'<div class="metric-card"><div class="label">🛡️ Insurance</div><div class="value">₹{result["insurance"]:,}</div></div>', unsafe_allow_html=True)
with m_col4:
    st.markdown(f'<div class="metric-card total-card"><div class="label">📋 Total On-Road</div><div class="value total-value">₹{result["total"]:,}</div></div>', unsafe_allow_html=True)

# --- CITY COMPARISON CHART ---
st.markdown('<div style="margin-top: 40px;"></div>', unsafe_allow_html=True)
st.markdown('### 📉 Regional Price Variance')

city_prices = []
for c, r in cities_rto.items():
    res = calculate_onroad_price(ex_price, r)
    city_prices.append({"City": c, "Price": res['total']})

df = pd.DataFrame(city_prices).sort_values("Price", ascending=True)

fig = go.Figure()

# Add the "Stems" (Lines)
for i in range(len(df)):
    fig.add_shape(
        type='line',
        x0=0, y0=i, x1=df.iloc[i]['Price'], y1=i,
        line=dict(color='#333', width=2)
    )

# Add the "Lollipops" (Markers)
fig.add_trace(go.Scatter(
    x=df['Price'],
    y=df['City'],
    mode='markers',
    marker=dict(
        color=['#00c2a0' if c == best_city else '#555' for c in df['City']],
        size=12,
        line=dict(color='#00c2a0', width=2)
    ),
    hovertemplate='Price: ₹%{x:,.0f}<extra></extra>'
))

fig.update_layout(
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    xaxis=dict(showgrid=True, gridcolor='#1a1a1a', title="", tickprefix="₹"),
    yaxis=dict(showgrid=False, title=""),
    showlegend=False,
    height=600,
    margin=dict(l=0, r=0, t=0, b=0)
)

st.plotly_chart(fig, use_container_width=True)

# --- SAVINGS INSIGHT ---
savings = result['total'] - best_price

if savings > 0:
    st.markdown(f"""
        <div class="savings-card">
            <div>
                <div style="color: #888; font-size: 14px;">Cheapest City to Buy</div>
                <div style="font-size: 24px; font-weight: bold;">{best_city}</div>
            </div>
            <div style="text-align: right;">
                <div style="color: #888; font-size: 12px;">Best Price</div>
                <div style="font-size: 32px; font-weight: bold; color: #00c2a0;">₹{best_price:,}</div>
                <div style="color: #00c2a0; font-size: 14px;">Save ₹{savings:,} vs {city}</div>
            </div>
        </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
        <div class="savings-card">
            <div style="font-size: 18px;">✨ You have selected the city with the <b>Best Price</b>!</div>
            <div style="font-size: 32px; font-weight: bold; color: #00c2a0;">₹{best_price:,}</div>
        </div>
    """, unsafe_allow_html=True)