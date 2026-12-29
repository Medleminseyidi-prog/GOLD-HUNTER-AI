
import unittest
import math
import io
from contextlib import redirect_stdout

from backtest import (
    calculate_ema,
    calculate_rsi,
    analyze_data
)


class TestGoldHunter(unittest.TestCase):

    def test_ema(self):
        prices = list(range(1, 251))
        result = calculate_ema(prices, 50)

        self.assertEqual(len(result), 250)
        self.assertIsNone(result[0])
        self.assertTrue(math.isfinite(result[-1]))

    def test_rsi(self):
        prices = list(range(1, 251))
        result = calculate_rsi(prices, 14)

        self.assertEqual(len(result), 250)
        self.assertAlmostEqual(result[-1], 100)

    def test_analysis(self):
        candles = []

        for i in range(250):
            price = 2000 + i

            candles.append({
                "timestamp": str(i),
                "open": price,
                "high": price + 2,
                "low": price - 2,
                "close": price + 1
            })

        output = io.StringIO()

        with redirect_stdout(output):
            analyze_data(candles)

        self.assertIn("قرار المحرك", output.getvalue())

    def test_invalid_period(self):
        with self.assertRaises(ValueError):
            calculate_ema([1, 2, 3], 0)


if __name__ == "__main__":
    unittest.main()
