import pandas as pd
from config import SYMBOLS

def backtest():
    results = {}

    initial_balance = 10000
    risk_per_trade = 0.02
    fee = 0.001
    stop_loss_pct = 0.015
    take_profit_pct = 0.05

    for symbol in SYMBOLS:
        df = pd.read_csv(f"data/{symbol}_final.csv").dropna()

        balance = initial_balance
        position = 0
        entry_price = 0
        position_size = 0

        trades = 0
        wins = 0

        prev_signal = 0  # 🔥 important

        for i in range(len(df)):
            signal = df['signal'].iloc[i]
            price = df['Close'].iloc[i]

            # =========================
            # 🟢 ENTRY (only on NEW signal)
            # =========================
            if signal == 1 and prev_signal != 1 and position == 0:
                position = 1
                entry_price = price
                position_size = balance * risk_per_trade
                trades += 1

            # =========================
            # 🔴 EXIT CONDITIONS
            # =========================
            elif position == 1:
                change_pct = (price - entry_price) / entry_price

                # Stop Loss
                if change_pct <= -stop_loss_pct:
                    loss = position_size * stop_loss_pct
                    balance -= loss
                    balance -= balance * fee
                    position = 0

                # Take Profit
                elif change_pct >= take_profit_pct:
                    profit = position_size * take_profit_pct
                    balance += profit
                    balance -= balance * fee
                    wins += 1
                    position = 0

                

            # 🔁 update previous signal
            prev_signal = signal

        # 📊 Metrics
        win_rate = (wins / trades * 100) if trades > 0 else 0
        profit_pct = ((balance - initial_balance) / initial_balance) * 100

        results[symbol] = {
            "Final Balance": round(balance, 2),
            "Trades": trades,
            "Win Rate (%)": round(win_rate, 2),
            "Profit (%)": round(profit_pct, 2)
        }

    return results


if __name__ == "__main__":
    results = backtest()

    print("\n=== BACKTEST RESULTS ===\n")
    for symbol, data in results.items():
        print(f"{symbol}:")
        for k, v in data.items():
            print(f"  {k}: {v}")
        print()