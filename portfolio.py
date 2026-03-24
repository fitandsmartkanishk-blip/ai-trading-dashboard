from predict import predict

def evaluate_portfolio():
    signals = predict()

    print("\n=== PORTFOLIO SIGNALS ===")

    for symbol, signal in signals.items():
        print(f"{symbol}: {signal}")

if __name__ == "__main__":
    evaluate_portfolio()