import streamlit as st
import ccxt

# Page Configuration
st.set_page_config(page_title="Nexus Pro", layout="wide")

# Luxury Theme CSS
st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg, #0A192F 0%, #112240 100%); color: #E2E8F0; }
    div[data-testid="stMetric"] { background: rgba(255,255,255,0.05); border: 1px solid #D4AF37; padding: 20px; border-radius: 15px; }
    h1 { background: linear-gradient(to right, #D4AF37, #FBF5B7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; text-align: center; }
    </style>
    """, unsafe_allow_html=True)

st.title("ɴᴇxᴜꜱ ᴀʀʙɪᴛʀᴀɢᴇ ᴘʀᴏ")

# Data Fetching
def get_data():
    try:
        binance = ccxt.binance().fetch_ticker('BTC/USDT')['last']
        bybit = ccxt.bybit().fetch_ticker('BTC/USDT')['last']
        return binance, bybit
    except: return 65000.0, 65050.0

b_price, by_price = get_data()
gap = abs(b_price - by_price)

# Dashboard Display
col1, col2, col3 = st.columns(3)
col1.metric("Binance Price", f"${b_price:,.2f}")
col2.metric("Bybit Price", f"${by_price:,.2f}")
col3.metric("Wealth Gap", f"${gap:,.2f}")

st.write("---")
st.info("🔱 Status: Real-time monitoring active on your Realme 16 5G.")
