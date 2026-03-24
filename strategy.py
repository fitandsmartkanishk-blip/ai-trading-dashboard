import pandas as pd
from config import SYMBOLS

def generate_signals():
    for symbol in SYMBOLS:
        print(f"Generating signals for {symbol}...")

        df = pd.read_csv(f"data/{symbol}_indicators.csv")

        def signal(row):
            score = 0

            # 📈 Trend
            if row['ema50'] > row['ema100']:
                score += 1
            else:
                score -= 1

            # 📊 RSI
            if row['rsi'] < 40:
                score += 1
            elif row['rsi'] > 60:
                score -= 1

            # ⚡ MACD
            if row['macd'] > 0:
                score += 1
            else:
                score -= 1

            # 📊 Confidence (0–100%)
            confidence = (abs(score) / 3) * 100

            # 🎯 Decision
            if score >= 2:
                return 1, confidence
            elif score <= -2:
                return -1, confidence
            else:
                return 0, confidence

        # Apply both signal + confidence
        df[['signal', 'confidence']] = df.apply(signal, axis=1, result_type='expand')

        df.to_csv(f"data/{symbol}_final.csv", index=False)

    print("Signals generated successfully!")

if __name__ == "__main__":
    generate_signals()