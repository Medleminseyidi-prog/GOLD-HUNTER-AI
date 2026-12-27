
"""
GOLD HUNTER AI
Version 0.1
Demo / Analysis Only
Market: XAUUSD
"""

from dataclasses import dataclass


@dataclass
class Candle:
    open: float
    high: float
    low: float
    close: float


def ema(values, period):
    if len(values) < period:
        return None

    result = sum(values[:period]) / period
    multiplier = 2 / (period + 1)

    for price in values[period:]:
        result = (price * multiplier) + (
            result * (1 - multiplier)
        )

    return result


def rsi(values, period=14):
    if len(values) <= period:
        return None

    changes = [
        values[i] - values[i - 1]
        for i in range(1, len(values))
    ]

    gains = [max(change, 0) for change in changes]
    losses = [max(-change, 0) for change in changes]

    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period

    for i in range(period, len(gains)):
        avg_gain = (
            avg_gain * (period - 1) + gains[i]
        ) / period

        avg_loss = (
            avg_loss * (period - 1) + losses[i]
        ) / period

    if avg_loss == 0:
        return 100.0

    return 100 - (100 / (1 + avg_gain / avg_loss))


def analyze_market(m15, m5):
    if len(m15) < 200 or len(m5) < 50:
        return "NO TRADE: Insufficient data"

    closes_15 = [c.close for c in m15]
    closes_5 = [c.close for c in m5]

    trend_fast = ema(closes_15, 50)
    trend_slow = ema(closes_15, 200)
    entry_ema = ema(closes_5, 50)
    momentum = rsi(closes_5, 14)

    if None in (trend_fast, trend_slow,
                entry_ema, momentum):
        return "NO TRADE: Indicators unavailable"

    last_price = closes_5[-1]

    bullish = (
        trend_fast > trend_slow
        and last_price > entry_ema
        and 50 < momentum < 70
    )

    bearish = (
        trend_fast < trend_slow
        and last_price < entry_ema
        and 30 < momentum < 50
    )

    if bullish:
        return "BUY SETUP: Await confirmation"

    if bearish:
        return "SELL SETUP: Await confirmation"

    return "NO TRADE"


def main():
    print("=" * 35)
    print("       GOLD HUNTER AI")
    print("=" * 35)
    print("Version: 0.1")
    print("Market: XAUUSD")
    print("Mode: Analysis Only")
    print("Live Trading: DISABLED")
    print("=" * 35)
    print("Waiting for market data...")


if __name__ == "__main__":
    main()
