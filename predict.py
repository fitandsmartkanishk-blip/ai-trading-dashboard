import pandas as pd
from config import SYMBOLS

def predict():
    signals = {}

    for symbol in SYMBOLS:
        df = pd.read_csv(f"data/{symbol}_final.csv")

        latest = df.iloc[-1]

        signal = latest['signal']
        confidence = latest['confidence']

        if signal == 1:
            signals[symbol] = ("BUY", confidence)
        elif signal == -1:
            signals[symbol] = ("SELL", confidence)
        else:
            signals[symbol] = ("HOLD", confidence)

    return signals