"""Basic tests for strategy generation."""
import pandas as pd
import numpy as np
from crypto_trading.strategies import generate_signals

def test_generate_signals_returns_list():
    rng = np.random.default_rng(42)
    n = 100
    close = 100 + np.cumsum(rng.normal(0, 1, n))
    df = pd.DataFrame({
        "close": close,
        "high": close + 1,
        "low": close - 1,
        "volume": rng.uniform(1000, 5000, n)
    })
    signals = generate_signals(df, "major")
    assert isinstance(signals, list)
    assert len(signals) >= 1
    assert "side" in signals[0]
