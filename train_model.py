import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os
from config import SYMBOLS

def train():
    os.makedirs("models", exist_ok=True)

    for symbol in SYMBOLS:
        df = pd.read_csv(f"data/{symbol}_final.csv").dropna()

        X = df[['rsi', 'macd']]
        y = df['signal']

        model = RandomForestClassifier()
        model.fit(X, y)

        joblib.dump(model, f"models/{symbol}.pkl")
        print(f"Model trained for {symbol}")

if __name__ == "__main__":
    train()