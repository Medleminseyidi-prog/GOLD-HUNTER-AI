
"""
GOLD HUNTER AI
Historical Data Validator
Version: 0.1
Purpose: Demo testing preparation only
"""

import csv
import sys
from datetime import datetime

REQUIRED_COLUMNS = [
    "timestamp",
    "open",
    "high",
    "low",
    "close"
]


def load_data(filename):
    candles = []

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file has no header.")

        missing = [
            col for col in REQUIRED_COLUMNS
            if col not in reader.fieldnames
        ]

        if missing:
            raise ValueError(
                f"Missing columns: {', '.join(missing)}"
            )

        for row_number, row in enumerate(reader, start=2):
            try:
                candle = {
                    "timestamp": row["timestamp"].strip(),
                    "open": float(row["open"]),
                    "high": float(row["high"]),
                    "low": float(row["low"]),
                    "close": float(row["close"])
                }

                if not (
                    candle["low"] <= candle["open"] <= candle["high"]
                    and candle["low"] <= candle["close"] <= candle["high"]
                ):
                    print(f"Invalid OHLC values at row {row_number}")
                    continue

                candles.append(candle)

            except (ValueError, TypeError):
                print(f"Invalid data at row {row_number}")

    return candles


def analyze_data(candles):
    if not candles:
        print("ERROR: No valid candles found.")
        return

    prices = [c["close"] for c in candles]

    print("\n" + "=" * 40)
    print("       GOLD HUNTER AI")
    print("       DATA VALIDATION")
    print("=" * 40)

    print(f"Valid candles: {len(candles)}")
    print(f"First close: {prices[0]}")
    print(f"Last close: {prices[-1]}")
    print(f"Highest close: {max(prices)}")
    print(f"Lowest close: {min(prices)}")

    print("-" * 40)
    print("Data status: READY FOR NEXT TESTING STAGE")
    print("Live trading: DISABLED")
    print("=" * 40)


def main():
    if len(sys.argv) != 2:
        print("Usage: python backtest.py XAUUSD.csv")
        return

    filename = sys.argv[1]

    try:
        candles = load_data(filename)
        analyze_data(candles)

    except FileNotFoundError:
        print("ERROR: CSV file not found.")

    except (ValueError, OSError) as error:
        print(f"ERROR: {error}")


if __name__ == "__main__":
    main()
