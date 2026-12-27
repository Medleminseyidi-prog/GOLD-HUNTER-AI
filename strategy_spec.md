
# GOLD HUNTER AI
## Strategy Specification - Version 0.1

### 1. Project Identity
Name: GOLD HUNTER AI
Market: XAUUSD
Platform: MetaTrader 5
Trading Style: Scalping
Target Trade Duration: 5-15 minutes
Mode: Automated
Initial Environment: Demo Only

### 2. Timeframes
- M15: Main market trend.
- M5: Entry confirmation.
- M1: Optional execution refinement.

### 3. Market Analysis
The system will evaluate:

- EMA 50 and EMA 200.
- Market structure.
- Higher highs and lower lows.
- Liquidity sweeps.
- BOS and CHoCH.
- RSI 14.
- ATR volatility.

### 4. BUY Conditions
A potential BUY setup requires:

1. Bullish market structure on M15.
2. Price above EMA 200 on M15.
3. A confirmed liquidity sweep below a recent M5 low.
4. Bullish structure confirmation on M5.
5. Acceptable spread and volatility.
6. Valid stop loss and take profit.

### 5. SELL Conditions
A potential SELL setup requires:

1. Bearish market structure on M15.
2. Price below EMA 200 on M15.
3. A confirmed liquidity sweep above a recent M5 high.
4. Bearish structure confirmation on M5.
5. Acceptable spread and volatility.
6. Valid stop loss and take profit.

### 6. Risk Management
Initial demo parameters:

- Risk per trade: 0.25%.
- Maximum daily loss: 1%.
- Maximum trades per day: 3.
- No Martingale.
- No uncontrolled position averaging.
- Every trade must have a stop loss.
- Emergency stop mechanism required.

### 7. Trade Management
- Target holding time: 5-15 minutes.
- Initial reward-to-risk target: 1.5:1.
- Avoid entering after an extended price move.
- Close positions according to predefined exit rules.
- Never force a trade when conditions are incomplete.

### 8. No Trade Conditions
The robot must not trade when:

- Market data is missing or invalid.
- Spread exceeds the configured limit.
- Daily loss limit is reached.
- Market conditions are unclear.
- Stop loss cannot be calculated safely.
- Trading execution is unavailable.

### 9. AI Responsibilities
AI will evaluate market conditions and classify opportunities.

Possible outputs:
- BUY
- SELL
- NO TRADE

AI cannot override risk management rules.

### 10. Testing Requirements
- Historical backtesting.
- Realistic spread and commission.
- Slippage testing.
- Demo forward testing.
- Performance reporting.
- Drawdown analysis.

### 11. Safety
Real money trading is disabled by default.

No live trading until the strategy passes predefined testing criteria.

Version: 0.1
Status: Experimental
