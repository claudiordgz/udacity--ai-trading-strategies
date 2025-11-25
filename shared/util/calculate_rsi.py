"""Calculate Relative Strength Index (RSI)."""
import pandas as pd
import numpy as np


def calculate_rsi(returns, window=14):
    """Compute the Relative Strength Index (RSI).

    Args:
        returns: Series of price changes or percentage returns.
        window: Look-back period for the RSI (default 14).

    Returns:
        Series of RSI values aligned with `returns`.
    """
    gain = returns.clip(lower=0)
    loss = -returns.clip(upper=0)

    avg_gain = gain.rolling(window=window, min_periods=window).mean()
    avg_loss = loss.rolling(window=window, min_periods=window).mean()

    # The replace() function below avoids division by zero
    rs = avg_gain / avg_loss.replace(0, np.nan)
    rsi = 100 - (100 / (1 + rs))
    return rsi.dropna()

