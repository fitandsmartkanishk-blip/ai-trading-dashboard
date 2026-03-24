import yfinance as yf
import os
from config import SYMBOLS, PERIOD, INTERVAL

def get_data():
    os.makedirs("data", exist_ok=True)

    for symbol in SYMBOLS:
        print(f"Fetching {symbol}...")
        df = yf.download(symbol, period=PERIOD, interval=INTERVAL)

        file_path = f"data/{symbol}.csv"
        df.to_csv(file_path)

if __name__ == "__main__":
    get_data()