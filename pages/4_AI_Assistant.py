import streamlit as st
from data.bike_data import bike_data
from data.city_data import cities_rto
from utils.calculations import calculate_onroad_price

# ── Page config ──────────────────────────────────────────────
st.set_page_config(page_title="MotoAI Assistant", page_icon="🏍️", layout="wide")

st.markdown("""
<style>
.chat-container { max-height: 480px; overflow-y: auto; padding: 1rem;
    border: 1px solid #e5e7eb; border-radius: 12px; background: #fafafa; margin-bottom: 1rem; }
.msg-bot { background: #EFF6FF; border-left: 4px solid #2563EB;
    padding: 10px 14px; border-radius: 8px; margin: 8px 0; font-size: 14px; }
.msg-user { background: #F0FDF4; border-left: 4px solid #16A34A;
    padding: 10px 14px; border-radius: 8px; margin: 8px 0; font-size: 14px; text-align: right; }
.metric-row { display: flex; gap: 10px; flex-wrap: wrap; margin: 8px 0; }
.metric-box { background: white; border: 1px solid #e5e7eb; border-radius: 8px;
    padding: 10px 14px; min-width: 130px; flex: 1; }
.metric-label { font-size: 11px; color: #6b7280; margin-bottom: 2px; }
.metric-value { font-size: 18px; font-weight: 600; color: #111827; }
.badge-green { background: #D1FAE5; color: #065F46; padding: 2px 8px;
    border-radius: 12px; font-size: 11px; font-weight: 500; }
.badge-amber { background: #FEF3C7; color: #92400E; padding: 2px 8px;
    border-radius: 12px; font-size: 11px; font-weight: 500; }
.chip { display: inline-block; background: #F3F4F6; border: 1px solid #E5E7EB;
    border-radius: 20px; padding: 4px 12px; margin: 3px; font-size: 12px;
    color: #374151; cursor: pointer; }
            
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
</style>
""", unsafe_allow_html=True)

# ── Init chat history ─────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "bot",
        "content": "Hi! I'm **MotoAI** 🏍️ — your smart bike pricing assistant. Select your bike & city, then ask me anything!",
        "type": "text"
    })

# ── Header ────────────────────────────────────────────────────
col_logo, col_title = st.columns([1, 10])
with col_logo:
    st.markdown("## 🤖")
with col_title:
    st.markdown("### MotoAI Assistant")
    st.caption("🟢 Online — Smart bike pricing, comparisons & recommendations")

st.divider()

# ── Selectors ────────────────────────────────────────────────
cols = st.columns(4)
with cols[0]: brand   = st.selectbox("Brand",   bike_data.keys(), key="brand")
with cols[1]: model   = st.selectbox("Model",   bike_data[brand].keys(), key="model")
with cols[2]: variant = st.selectbox("Variant", bike_data[brand][model].keys(), key="variant")
with cols[3]: city    = st.selectbox("City",    cities_rto.keys(), key="city")

ex_price = bike_data[brand][model][variant]
rate     = cities_rto[city]
result   = calculate_onroad_price(ex_price, rate)

def fmt(n): return f"₹{int(n):,}"

# ── Intent engine ────────────────────────────────────────────
def get_response(q: str) -> dict:
    q = q.lower()

    if any(w in q for w in ["price", "cost", "how much", "onroad", "on-road"]):
        return {"type": "price_breakdown", "data": result}

    if any(w in q for w in ["rto", "tax", "registration"]):
        return {"type": "rto", "data": result}

    if any(w in q for w in ["cheap", "lowest", "minimum", "best deal"]):
        min_city = min(cities_rto, key=cities_rto.get)
        min_res  = calculate_onroad_price(ex_price, cities_rto[min_city])
        return {"type": "cheapest", "data": {"city": min_city, "result": min_res, "current": result}}

    if any(w in q for w in ["compare", "all cities", "which city"]):
        prices = {c: calculate_onroad_price(ex_price, r) for c, r in cities_rto.items()}
        return {"type": "compare", "data": prices}

    if any(w in q for w in ["save", "saving", "difference"]):
        min_city = min(cities_rto, key=cities_rto.get)
        min_res  = calculate_onroad_price(ex_price, cities_rto[min_city])
        savings  = result["total"] - min_res["total"]
        return {"type": "savings", "data": {"savings": savings, "min_city": min_city,
                                             "min_price": min_res["total"], "current": result["total"]}}

    if "insurance" in q:
        return {"type": "insurance", "data": result}

    if any(w in q for w in ["emi", "loan", "finance", "monthly"]):
        loan  = result["total"] * 0.80
        emi24 = (loan * 1.09) / 24
        emi36 = (loan * 1.135) / 36
        return {"type": "emi", "data": {"down": result["total"] * 0.2,
                                         "loan": loan, "emi24": emi24, "emi36": emi36,
                                         "total": result["total"]}}

    if any(w in q for w in ["recommend", "should i", "worth", "good bike"]):
        seg = "entry" if result["total"] < 120000 else "mid" if result["total"] < 220000 else "premium"
        return {"type": "recommend", "data": {"segment": seg, "result": result}}

    if any(w in q for w in ["expensive", "highest", "costly"]):
        max_city = max(cities_rto, key=cities_rto.get)
        max_res  = calculate_onroad_price(ex_price, cities_rto[max_city])
        return {"type": "expensive", "data": {"city": max_city, "result": max_res}}

    return {"type": "help"}

# ── Render a response dict ────────────────────────────────────
def render_response(resp: dict):
    t, d = resp["type"], resp.get("data", {})

    if t == "price_breakdown":
        st.markdown(f"**On-road price — {brand} {model} ({variant}) in {city}**")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Ex-showroom",   fmt(d["ex_showroom"]))
        c2.metric(f"RTO ({int(rate*100)}%)", fmt(d["rto"]))
        c3.metric("Insurance",     fmt(d["insurance"]))
        c4.metric("Total on-road", fmt(d["total"]), delta="All-in")

    elif t == "rto":
        st.info(f"**RTO in {city}:** {int(rate*100)}% → {fmt(d['rto'])} on {fmt(d['ex_showroom'])}")

    elif t == "cheapest":
        st.success(f"🏆 Cheapest city: **{d['city']}** — {fmt(d['result']['total'])}")
        st.caption(f"vs {city}: {fmt(d['current']['total'])} (extra {fmt(d['current']['total'] - d['result']['total'])})")

    elif t == "compare":
        st.markdown("**City comparison (cheapest → costliest)**")
        rows = sorted(d.items(), key=lambda x: x[1]["total"])
        for i, (c, r) in enumerate(rows):
            badge = "🟢 Cheapest" if i == 0 else ("🔴 Costliest" if i == len(rows)-1 else "")
            st.write(f"`{c}` — **{fmt(r['total'])}** {badge}")

    elif t == "savings":
        savings = d["savings"]
        st.success(f"💸 Buy in **{d['min_city']}** and save **{fmt(savings)}**")
        pct = (savings / d["current"]) * 100
        st.progress(min(pct / 20, 1.0), text=f"{pct:.1f}% cheaper than {city}")

    elif t == "insurance":
        c1, c2 = st.columns(2)
        c1.metric("Comprehensive", fmt(d["insurance"]))
        c2.metric("3rd party est.", fmt(d["insurance"] * 0.45))

    elif t == "emi":
        st.markdown(f"**EMI options for {fmt(d['total'])} on-road**")
        c1, c2, c3 = st.columns(3)
        c1.metric("Down payment (20%)", fmt(d["down"]))
        c2.metric("24-month EMI", fmt(d["emi24"]) + "/mo", delta="~9% interest")
        c3.metric("36-month EMI", fmt(d["emi36"]) + "/mo", delta="~13.5% interest")

    elif t == "recommend":
        segs = {"entry": ("✅ Great commuter buy!", "green"),
                "mid":   ("⚡ Solid mid-range pick!", "blue"),
                "premium": ("🔥 Premium performance bike!", "violet")}
        label, color = segs[d["segment"]]
        st.markdown(f"**{label}** — {brand} {model} sits in the **{d['segment']}** segment at {fmt(d['result']['total'])}")

    elif t == "expensive":
        st.warning(f"⚠️ Costliest city: **{d['city']}** — {fmt(d['result']['total'])}")

    else:
        st.markdown("""
        **I can help with:**  
        `What's the on-road price?` · `Compare all cities` · `Cheapest city?`  
        `How much can I save?` · `Insurance cost?` · `EMI options` · `Should I buy it?`
        """)

# ── Chat display (compatible with old Streamlit) ─────────────
for msg in st.session_state.messages:
    if msg["role"] == "bot":
        st.markdown("🤖 **MotoAI:**")
        if msg.get("type") == "response":
            render_response(msg["resp"])
        else:
            st.markdown(msg["content"])
        st.markdown("---")
    else:
        st.markdown(f"👤 **You:** {msg['content']}")
        st.markdown("---")

# ── Free-text input (compatible) ─────────────────────────────
prompt = st.text_input("💬 Ask about price, EMI, city comparison, savings...", key="user_input")
send  = st.button("Send", use_container_width=True)

if send and prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    resp = get_response(prompt)
    st.session_state.messages.append({"role": "bot", "type": "response", "resp": resp})
    st.experimental_rerun()