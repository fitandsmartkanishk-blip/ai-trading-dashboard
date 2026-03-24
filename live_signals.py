import time
from fetch_data import get_data
from indicators import add_indicators
from strategy import generate_signals
from predict import predict
from alerts import send_alert

def run_live():
    print("🚀 Starting Live Trading System...\n")

    last_signals = {}  # store previous signals

    while True:
        try:
            print("\n=== RUNNING LIVE ANALYSIS ===\n")

            # 🔄 Update system
            get_data()
            add_indicators()
            generate_signals()

            # 📊 Get signals + confidence
            signals = predict()

            print("\n=== LIVE SIGNALS ===")

            for symbol, (signal, confidence) in signals.items():
                print(f"{symbol}: {signal} ({confidence:.1f}%)")

             # 🔔 Send alert ONLY for BUY/SELL (ignore HOLD)
            if signal in ["BUY", "SELL"]:

        # Send only if changed
                if symbol not in last_signals or last_signals[symbol] != signal:

                    if signal == "BUY":
                        send_alert(f"🚀 {symbol}: BUY ({confidence:.1f}%)")

            elif signal == "SELL":
                send_alert(f"🔻 {symbol}: SELL ({confidence:.1f}%)")

            last_signals[symbol] = signal

            print("\n⏳ Waiting 60 seconds...\n")
            time.sleep(60)

        except Exception as e:
            print("⚠️ Error occurred:", e)
            print("Retrying in 60 seconds...")
            time.sleep(60)


if __name__ == "__main__":
    run_live()