
"""
GOLD HUNTER AI
Gold Analysis Engine
Version 1.0
Demo testing only
"""

import csv
import sys
import math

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
            raise ValueError("ملف الأسعار فارغ")

        reader.fieldnames = [
            name.strip() for name in reader.fieldnames
        ]

        missing = [
            col for col in REQUIRED_COLUMNS
            if col not in reader.fieldnames
        ]

        if missing:
            raise ValueError(
                "أعمدة ناقصة: " + ", ".join(missing)
            )

        for line_number, row in enumerate(reader, start=2):
            try:
                candle = {
                    "timestamp": row["timestamp"].strip(),
                    "open": float(row["open"]),
                    "high": float(row["high"]),
                    "low": float(row["low"]),
                    "close": float(row["close"])
                }

                if not all(
                    math.isfinite(candle[key])
                    for key in ["open", "high", "low", "close"]
                ):
                    raise ValueError("قيمة غير صالحة")

                if not candle["timestamp"]:
                    raise ValueError("التاريخ فارغ")

                if min(
                    candle["open"],
                    candle["high"],
                    candle["low"],
                    candle["close"]
                ) <= 0:
                    raise ValueError("السعر يجب أن يكون موجباً")

                if candle["high"] < max(
                    candle["open"], candle["close"], candle["low"]
                ):
                    raise ValueError("أعلى سعر غير صحيح")

                if candle["low"] > min(
                    candle["open"], candle["close"], candle["high"]
                ):
                    raise ValueError("أقل سعر غير صحيح")

                candles.append(candle)

            except (ValueError, TypeError, AttributeError) as error:
                raise ValueError(
                    f"خطأ في السطر {line_number}: {error}"
                )

    if len(candles) < 200:
        raise ValueError(
            "نحتاج إلى 200 شمعة على الأقل للتحليل"
        )

    return candles


def calculate_ema(prices, period):
    result = [None] * len(prices)

    multiplier = 2 / (period + 1)

    current = sum(prices[:period]) / period
    result[period - 1] = current

    for i in range(period, len(prices)):
        current = (
            prices[i] * multiplier
            + current * (1 - multiplier)
        )

        result[i] = current

    return result


def calculate_rsi(prices, period=14):
    result = [None] * len(prices)

    gains = []
    losses = []

    for i in range(1, period + 1):
        change = prices[i] - prices[i - 1]

        gains.append(max(change, 0))
        losses.append(max(-change, 0))

    avg_gain = sum(gains) / period
    avg_loss = sum(losses) / period

    def get_value(gain, loss):
        if loss == 0:
            return 100 if gain > 0 else 50

        strength = gain / loss
        return 100 - (100 / (1 + strength))

    result[period] = get_value(avg_gain, avg_loss)

    for i in range(period + 1, len(prices)):
        change = prices[i] - prices[i - 1]

        gain = max(change, 0)
        loss = max(-change, 0)

        avg_gain = (
            avg_gain * (period - 1) + gain
        ) / period

        avg_loss = (
            avg_loss * (period - 1) + loss
        ) / period

        result[i] = get_value(avg_gain, avg_loss)

    return result


def analyze_data(candles):

    prices = [candle["close"] for candle in candles]

    ema50 = calculate_ema(prices, 50)
    ema200 = calculate_ema(prices, 200)
    rsi = calculate_rsi(prices, 14)

    last = len(prices) - 1

    price = prices[last]
    fast = ema50[last]
    slow = ema200[last]
    strength = rsi[last]

    if fast > slow and price > fast and 50 < strength < 70:
        signal = "شراء"

    elif fast < slow and price < fast and 30 < strength < 50:
        signal = "بيع"

    else:
        signal = "انتظار"

    print("\n" + "=" * 35)
    print("       صائد الذهب")
    print("=" * 35)

    print("عدد الشموع:", len(candles))
    print("آخر تاريخ:", candles[last]["timestamp"])
    print("آخر سعر:", price)

    print("-" * 35)

    print("المتوسط 50:", round(fast, 3))
    print("المتوسط 200:", round(slow, 3))
    print("قوة الحركة:", round(strength, 2))

    print("-" * 35)

    print("قرار المحرك:", signal)

    print("=" * 35)
    print("التداول الحقيقي: متوقف")
    print("التحليل التجريبي: يعمل")
    print("=" * 35)


def main():

    if len(sys.argv) != 2:
        print("يرجى تحديد اسم ملف الأسعار")
        print("مثال: python backtest.py gold.csv")
        return

    filename = sys.argv[1]

    try:
        candles = load_data(filename)
        analyze_data(candles)

    except FileNotFoundError:
        print("لم يتم العثور على ملف الأسعار")

    except (ValueError, OSError) as error:
        print("حدث خطأ:", error)


if __name__ == "__main__":
    main()
