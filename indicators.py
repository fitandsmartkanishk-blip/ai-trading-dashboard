import pandas as pd
import ta
from config import SYMBOLS

def add_indicators():
    for symbol in SYMBOLS:
        print(f"Adding indicators for {symbol}...")

        df = pd.read_csv(f"data/{symbol}.csv")

        # Convert to numeric
        df['Close'] = pd.to_numeric(df['Close'], errors='coerce')

        # Indicators
        df['rsi'] = ta.momentum.RSIIndicator(df['Close']).rsi()

        macd = ta.trend.MACD(df['Close'])
        df['macd'] = macd.macd()

        # Use EMA 50 & EMA 100 (faster + fewer NaN issues)
        df['ema50'] = ta.trend.EMAIndicator(df['Close'], window=50).ema_indicator()
        df['ema100'] = ta.trend.EMAIndicator(df['Close'], window=100).ema_indicator()

        # ✅ IMPORTANT: Drop NaN AFTER all indicators
        df = df.dropna()

        df.to_csv(f"data/{symbol}_indicators.csv", index=False)

    print("Indicators added successfully!")

if __name__ == "__main__":
    add_indicators()