# Trading Strategies (v129)

Paper-only multi-factor adaptive signals per asset class.

## Indicators Used
- RSI (14)
- MACD histogram
- Bollinger %B
- Donchian channel position (20)
- Supertrend proxy
- Enhanced Keltner channel position
- CCI (20)
- Stochastic (14)
- Williams %R (14)
- Momentum (10)
- ADX proxy
- Parabolic SAR direction proxy
- OBV proxy / volume confirmation
- Ichimoku cloud proxy
- VWAP deviation proxy
- Multi-horizon EMAs (9/21/50/200)
- Multi-timeframe alignment stub
- Volume delta and confirmation
- Liquidity proxy (for DeFi)

## Asset Class Adaptation
Weights and thresholds adapt based on asset class (major, high_vol/small_alt, stable, perp, defi) and detected regime (trend strength via ADX + multi-horizon + Supertrend/SAR/Ichimoku alignment + volume/OBV confirmation + multi-TF).

## Risk Gates
Signals are subject to adaptive thresholds and can be vetoed by anomaly detection (volatility spikes, residual extremes, autocorrelation, etc.). Circuit breakers protect against cascading issues.

## Output
Signals include side (buy/sell/hold), score, key indicator values, and reason. All paper-only; no execution.
