import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Trading Dashboard", layout="wide")

st.title("📊 AI Trading Dashboard")

# Asset selection
symbols = ["BTC-USD", "ETH-USD", "AAPL", "TSLA", "RELIANCE.NS", "TCS.NS", "EURUSD=X"]
symbol = st.selectbox("Select Asset", symbols)

df = pd.read_csv(f"data/{symbol}_final.csv")

# =========================
# 📊 TOP METRICS
# =========================
latest_price = df['Close'].iloc[-1]
latest_rsi = df['rsi'].iloc[-1]
latest_signal = df['signal'].iloc[-1]
latest_conf = df['confidence'].iloc[-1]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Price", round(latest_price, 2))
col2.metric("RSI", round(latest_rsi, 2))

if latest_signal == 1:
    col3.metric("Signal", "BUY 🚀")
elif latest_signal == -1:
    col3.metric("Signal", "SELL 🔻")
else:
    col3.metric("Signal", "HOLD ⏸️")

col4.metric("Confidence", f"{round(latest_conf,1)}%")

# =========================
# 📈 CHARTS
# =========================
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12,8), sharex=True)

# Price + EMA
ax1.plot(df['Close'], label="Price")
ax1.plot(df['ema50'], linestyle='--', label="EMA 50")
ax1.plot(df['ema100'], linestyle='--', label="EMA 100")

# Buy/Sell signals
buy = df[df['signal'] == 1]
sell = df[df['signal'] == -1]

ax1.scatter(buy.index, buy['Close'], marker='^')
ax1.scatter(sell.index, sell['Close'], marker='v')

ax1.legend()
ax1.set_title("Price & Signals")

# RSI
ax2.plot(df['rsi'], label="RSI")
ax2.axhline(70, linestyle='--')
ax2.axhline(30, linestyle='--')
ax2.legend()
ax2.set_title("RSI Indicator")

st.pyplot(fig)