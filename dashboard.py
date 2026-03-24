import pandas as pd
import matplotlib.pyplot as plt

def show_dashboard(symbol="BTC-USD"):
    df = pd.read_csv(f"data/{symbol}_final.csv")

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12,8), sharex=True)

    # 📈 PRICE + EMA
    ax1.plot(df['Close'], label="Price")
    ax1.plot(df['ema50'], linestyle='--', label="EMA 50")
    ax1.plot(df['ema100'], linestyle='--', label="EMA 100")

    # Buy signals
    buy = df[df['signal'] == 1]
    ax1.scatter(buy.index, buy['Close'], marker='^')

    # Sell signals
    sell = df[df['signal'] == -1]
    ax1.scatter(sell.index, sell['Close'], marker='v')

    ax1.set_title(f"{symbol} Price & Signals")
    ax1.legend()

    # 📊 RSI
    ax2.plot(df['rsi'], label="RSI")
    ax2.axhline(70, linestyle='--')
    ax2.axhline(30, linestyle='--')
    ax2.set_title("RSI Indicator")
    ax2.legend()

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    symbols = ["BTC-USD", "AAPL", "RELIANCE.NS"]

    for s in symbols:
        show_dashboard(s)