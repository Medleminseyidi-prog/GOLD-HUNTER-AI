
# GOLD HUNTER AI
## XAUUSD Trading Strategy Specification v2.0

### 1. Mission
Build an intelligent XAUUSD analysis engine
that identifies market trends and trading opportunities.

### 2. Indicators
- EMA 50
- EMA 200
- RSI 14
- MACD (12, 26, 9)
- ATR 14

### 3. Timeframes
- H1: Main trend
- M15: Trading opportunity
- M5: Entry confirmation

### 4. Trading Decisions
BUY:
- Price above EMA 50 and EMA 200.
- EMA 50 above EMA 200.
- MACD above signal.
- RSI between 50 and 70.

SELL:
- Price below EMA 50 and EMA 200.
- EMA 50 below EMA 200.
- MACD below signal.
- RSI between 30 and 50.

WAIT:
- Conflicting or insufficient signals.

### 5. Risk Management
- Initial risk target: 0.25% per trade.
- Initial daily loss limit: 1%.
- Stop loss based on ATR.
- Target risk/reward ratio: 1:2.
- No automatic live trading during development.

### 6. Testing
- Use historical XAUUSD data.
- Include spread and slippage in future tests.
- Avoid look-ahead bias.
- Evaluate drawdown and profit factor.
- Test on demo before any live deployment.

### 7. Future MT5 Integration
- Develop an MQL5 Expert Advisor.
- Connect signals to MT5.
- Calculate position size safely.
- Add news and volatility filters.
- Add emergency stop controls.

### 8. Current Status
Prototype analysis engine and preliminary backtest.
Not connected to MT5.
Not approved for live trading.
