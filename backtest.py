
import sys
import pandas as pd
from gold_hunter import analyze_data

def run_backtest(filename):
    df = pd.read_csv(filename)

    required = ["open", "high", "low", "close"]
    df.columns = [c.strip().lower() for c in df.columns]

    for col in required:
        if col not in df.columns:
            raise ValueError(f"Missing column: {col}")

    trades = []
    wins = 0
    losses = 0

    for i in range(200, len(df) - 1):
        history = df.iloc[:i + 1].copy()

        try:
            signal = analyze_data(history)
        except (ValueError, KeyError):
            continue

        if signal["decision"] == "WAIT":
            continue

        entry = float(df.iloc[i + 1]["open"])
        sl = signal["stop_loss"]
        tp = signal["take_profit"]

        if sl is None or tp is None:
            continue

        future = df.iloc[i + 1:]

        outcome = "OPEN"

        for _, candle in future.iterrows():
            if signal["decision"] == "BUY":
                if candle["low"] <= sl:
                    outcome = "LOSS"
                    break
                if candle["high"] >= tp:
                    outcome = "WIN"
                    break
            else:
                if candle["high"] >= sl:
                    outcome = "LOSS"
                    break
                if candle["low"] <= tp:
                    outcome = "WIN"
                    break

        if outcome == "WIN":
            wins += 1
        elif outcome == "LOSS":
            losses += 1

        trades.append(outcome)

    total = wins + losses

    print("GOLD HUNTER AI BACKTEST")
    print("----------------------")
    print("Total trades:", len(trades))
    print("Wins:", wins)
    print("Losses:", losses)
    print(
        "Win rate:",
        round(wins / total * 100, 2) if total else 0,
        "%"
    )
    print("Unresolved:", trades.count("OPEN"))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python backtest.py XAUUSD.csv")
        sys.exit(1)

    run_backtest(sys.argv[1])
