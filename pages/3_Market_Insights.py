import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from data.city_data import cities_rto
from data.bike_data import bike_data
from utils.calculations import calculate_onroad_price

# --- PAGE CONFIG ---
st.set_page_config(page_title="Advanced Market Insights", layout="wide")

# --- FUTURISTIC CUSTOM CSS ---
st.markdown("""
    <style>
    /* Main Background */
    .stApp { background-color: #050505; color: #ffffff; }
    
    /* Futuristic Header (Matching Reference Image) */
    .header-box {
        display: flex;
        align-items: center;
        gap: 20px;
        margin-bottom: 5px;
    }
    .header-icon {
        background: linear-gradient(135deg, #00c2a0 0%, #002b24 100%);
        padding: 12px;
        border-radius: 10px;
        box-shadow: 0 0 15px rgba(0, 194, 160, 0.3);
        display: flex;
        align-items: center;
        justify-content: center;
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
    .main-title {
        font-family: 'Inter', sans-serif;
        font-size: 34px;
        font-weight: 800;
        letter-spacing: -0.5px;
        margin: 0;
    }
    .subtitle {
        color: #71717a;
        font-size: 16px;
        margin-bottom: 30px;
        margin-left: 2px;
    }

    /* Glassmorphism Selection Boxes */
    div[data-baseweb="select"] > div {
        background-color: #111111 !important;
        border: 1px solid #222 !important;
        border-radius: 8px !important;
    }

    /* Modern Insight Cards */
    .insight-container {
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
        border: 1px solid #1f1f1f;
        transition: transform 0.3s ease;
    }
    .insight-container:hover { transform: translateY(-5px); }
    
    .card-cheapest { 
        background: linear-gradient(180deg, #001a16 0%, #050505 100%); 
        border-top: 2px solid #00c2a0;
        box-shadow: 0 10px 30px rgba(0, 194, 160, 0.1);
    }
    .card-costliest { 
        background: linear-gradient(180deg, #1a0a0a 0%, #050505 100%); 
        border-top: 2px solid #ff4b4b;
        box-shadow: 0 10px 30px rgba(255, 75, 75, 0.1);
    }
    .card-avg { 
        background: linear-gradient(180deg, #0a111a 0%, #050505 100%); 
        border-top: 2px solid #007bff;
        box-shadow: 0 10px 30px rgba(0, 123, 255, 0.1);
    }

    .card-label { color: #a1a1aa; font-size: 13px; font-weight: 600; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 10px; }
    .card-city { font-size: 28px; font-weight: 800; margin-bottom: 5px; color: #fff; }
    .card-price { font-size: 18px; color: #71717a; font-family: 'Monospace'; }
    
    /* Futuristic Smart Insight */
    .smart-insight-box {
        background: linear-gradient(90deg, rgba(0, 194, 160, 0.08) 0%, rgba(5, 5, 5, 1) 100%);
        border: 1px solid rgba(0, 194, 160, 0.2);
        border-left: 4px solid #00c2a0;
        border-radius: 12px;
        padding: 30px;
        margin-top: 40px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER SECTION (Redesigned for Futuristic UI) ---
st.markdown("""
    <div class="header-box">
        <div class="header-icon">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/></svg>
        </div>
        <h1 class="main-title">Advanced Market Insights</h1>
    </div>
    <p class="subtitle">Deep analytics and visualization for informed decisions</p>
""", unsafe_allow_html=True)

# --- SELECTION FILTERS ---
col1, col2, col3, col4 = st.columns(4)
with col1: brand = st.selectbox("Brand", list(bike_data.keys()))
with col2: model = st.selectbox("Model", list(bike_data[brand].keys()))
with col3: variant = st.selectbox("Variant", list(bike_data[brand][model].keys()))
with col4: selected_city = st.selectbox("City", list(cities_rto.keys()))

ex_price = bike_data[brand][model][variant]

# --- DATA PREPARATION ---
data = []
for city, rate in cities_rto.items():
    result = calculate_onroad_price(ex_price, rate)
    data.append({
        "City": city,
        "RTO %": rate * 100,
        "RTO Cost": result["rto"],
        "Insurance": result["insurance"],
        "Total Price": result["total"]
    })
df = pd.DataFrame(data)

# --- KEY INSIGHTS ROW ---
st.markdown("<br>", unsafe_allow_html=True)
cheapest_row = df.loc[df["Total Price"].idxmin()]
costliest_row = df.loc[df["Total Price"].idxmax()]
avg_price = df['Total Price'].mean()

colA, colB, colC = st.columns(3)

with colA:
    st.markdown(f"""<div class="insight-container card-cheapest">
        <div class="card-label">↘️ Lowest Market Price</div>
        <div class="card-city">{cheapest_row['City']}</div>
        <div class="card-price">₹ {cheapest_row['Total Price']:,}</div>
    </div>""", unsafe_allow_html=True)

with colB:
    st.markdown(f"""<div class="insight-container card-costliest">
        <div class="card-label">↗️ Premium Market Price</div>
        <div class="card-city">{costliest_row['City']}</div>
        <div class="card-price">₹ {costliest_row['Total Price']:,}</div>
    </div>""", unsafe_allow_html=True)

with colC:
    st.markdown(f"""<div class="insight-container card-avg">
        <div class="card-label">📊 Ecosystem Average</div>
        <div class="card-city">₹ {int(avg_price):,}</div>
        <div class="card-price">Analyzed across {len(df)} hubs</div>
    </div>""", unsafe_allow_html=True)

# --- VISUALIZATION GRID ---
st.markdown("### 🌐 Market Intelligence Grid")

# Row 1
vcol1, vcol2 = st.columns(2)
with vcol1:
    st.markdown("##### 📍 Regional Pricing Delta")
    fig1 = px.bar(df, y="City", x="Total Price", orientation='h', template="plotly_dark",
                  color="Total Price", color_continuous_scale=['#0a0a0a', '#00c2a0'])
    fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', showlegend=False, margin=dict(l=0, r=0, t=20, b=0))
    st.plotly_chart(fig1, use_container_width=True)

with vcol2:
    st.markdown("##### 📈 Regulatory (RTO) Impact Matrix")
    fig2 = px.scatter(df, x="RTO %", y="Total Price", size="RTO Cost", color="Total Price",
                      template="plotly_dark", color_continuous_scale='Tealgrn')
    fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=20, b=0))
    st.plotly_chart(fig2, use_container_width=True)

# Row 2
vcol3, vcol4 = st.columns(2)
with vcol3:
    st.markdown(f"##### 🍩 Price Architecture: {selected_city}")
    sel_res = calculate_onroad_price(ex_price, cities_rto[selected_city])
    fig3 = go.Figure(data=[go.Pie(labels=["Ex-Showroom", "RTO", "Insurance"],
                                 values=[ex_price, sel_res["rto"], sel_res["insurance"]],
                                 hole=.7, marker_colors=['#ffffff', '#00c2a0', '#1f1f1f'])])
    fig3.update_layout(template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=20, b=0))
    st.plotly_chart(fig3, use_container_width=True)

with vcol4:
    st.markdown("##### 📊 Fixed vs Variable Cost Split")
    fig4 = px.bar(df, x="City", y=["RTO Cost", "Insurance"], barmode="group",
                  template="plotly_dark", color_discrete_sequence=['#00c2a0', '#333333'])
    fig4.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=20, b=0))
    st.plotly_chart(fig4, use_container_width=True)

# Row 3
st.markdown("---")
vcol5, vcol6 = st.columns([1, 1])
with vcol5:
    st.markdown("##### 🔥 Statistical Correlation Heatmap")
    corr = df[["RTO %", "RTO Cost", "Insurance", "Total Price"]].corr()
    fig7 = px.imshow(corr, text_auto=".2f", color_continuous_scale=['#050505', '#00c2a0'], template="plotly_dark")
    fig7.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=20, b=0))
    st.plotly_chart(fig7, use_container_width=True)

with vcol6:
    st.markdown("##### 🏆 Efficiency Rankings (Top 5)")
    top5 = df.sort_values("Total Price").head(5)
    fig6 = px.bar(top5, x="City", y="Total Price", template="plotly_dark", color_discrete_sequence=['#00c2a0'])
    fig6.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=20, b=0))
    st.plotly_chart(fig6, use_container_width=True)

# --- SMART INSIGHT ---
savings = costliest_row['Total Price'] - cheapest_row['Total Price']
st.markdown(f"""
    <div class="smart-insight-box">
        <h4 style="color: #00c2a0; margin-top: 0; display: flex; align-items: center; gap: 10px;">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"></path><polyline points="3.27 6.96 12 12.01 20.73 6.96"></polyline><line x1="12" y1="22.08" x2="12" y2="12"></line></svg>
            Market Intelligence Report
        </h4>
        <p>Purchasing in <b style="color: #00c2a0;">{cheapest_row['City']}</b> optimizes your capital expenditure with a total price of ₹ {cheapest_row['Total Price']:,}.</p>
        <p>Market friction is highest in <b style="color: #ff4b4b;">{costliest_row['City']}</b>, primarily driven by peak-tier RTO percentages.</p>
        <p style="font-size: 18px; color: #00c2a0; margin-top: 20px;">
            <b>Potential Arbitrage Savings: ₹ {int(savings):,}</b>
        </p>
    </div>
""", unsafe_allow_html=True)