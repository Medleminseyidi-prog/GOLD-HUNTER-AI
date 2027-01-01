
import pandas as pd
import numpy as np

# GOLD HUNTER AI - XAUUSD
# Analysis Engine v2.0

RISK_PERCENT = 0.25
RISK_REWARD = 2.0

def calculate_rsi(series, period=14):
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(
        alpha=1/period, adjust=False
    ).mean()

    avg_loss = loss.ewm(
        alpha=1/period, adjust=False
    ).mean()

    rs = avg_gain / avg_loss.replace(0, np.nan)
    return 100 - (100 / (1 + rs))

def analyze_data(df):
    df.columns = [c.strip().lower() for c in df.columns]

    required = ["open", "high", "low", "close"]
    if not all(c in df.columns for c in required):
        raise ValueError("CSV must contain OHLC columns")

    df = df.copy()

    for col in required:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=required)

    if len(df) < 200:
        raise ValueError("Need at least 200 candles")

    df["ema50"] = df["close"].ewm(span=50).mean()
    df["ema200"] = df["close"].ewm(span=200).mean()

    df["rsi"] = calculate_rsi(df["close"])

    fast = df["close"].ewm(span=12).mean()
    slow = df["close"].ewm(span=26).mean()
    df["macd"] = fast - slow
    df["signal"] = df["macd"].ewm(span=9).mean()

    previous_close = df["close"].shift(1)

    tr = pd.concat([
        df["high"] - df["low"],
        (df["high"] - previous_close).abs(),
        (df["low"] - previous_close).abs()
    ], axis=1).max(axis=1)

    df["atr"] = tr.rolling(14).mean()

    last = df.iloc[-1]

    bullish = (
        last["close"] > last["ema50"] >
        last["ema200"] and
        last["macd"] > last["signal"] and
        50 < last["rsi"] < 70
    )

    bearish = (
        last["close"] < last["ema50"] <
        last["ema200"] and
        last["macd"] < last["signal"] and
        30 < last["rsi"] < 50
    )

    price = float(last["close"])
    atr = float(last["atr"])

    if not np.isfinite(atr) or atr <= 0:
        raise ValueError("ATR data unavailable")

    if bullish:
        decision = "BUY"
        stop_loss = price - 1.5 * atr
        take_profit = price + 3 * atr

    elif bearish:
        decision = "SELL"
        stop_loss = price + 1.5 * atr
        take_profit = price - 3 * atr

    else:
        decision = "WAIT"
        stop_loss = None
        take_profit = None

    return {
        "symbol": "XAUUSD",
        "decision": decision,
        "price": round(price, 3),
        "trend": (
            "BULLISH" if price > last["ema200"]
            else "BEARISH"
        ),
        "ema50": round(float(last["ema50"]), 3),
        "ema200": round(float(last["ema200"]), 3),
        "rsi": round(float(last["rsi"]), 2),
        "macd": round(float(last["macd"]), 5),
        "atr": round(atr, 3),
        "stop_loss": (
            round(stop_loss, 3)
            if stop_loss is not None else None
        ),
        "take_profit": (
            round(take_profit, 3)
            if take_profit is not None else None
        ),
        "risk_percent": RISK_PERCENT,
        "risk_reward": RISK_REWARD
    }

def load_data(filename):
    return pd.read_csv(filename)

if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python gold_hunter.py XAUUSD.csv")
        sys.exit(1)

    data = load_data(sys.argv[1])
    result = analyze_data(data)

    for key, value in result.items():
        print(f"{key}: {value}")
