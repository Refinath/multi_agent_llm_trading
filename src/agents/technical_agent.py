"""
TechnicalAgent computes simple technical indicators to generate buy/sell signals.

Specifically, it uses a **moving‑average crossover** strategy: when the short‑term
moving average crosses above the long‑term moving average, a bullish signal is
generated; when it crosses below, a bearish signal is generated.  Moving‑average
crossovers are commonly used in technical analysis to identify potential entry
and exit points【312451502789960†L124-L144】.
"""

from __future__ import annotations

from typing import Any, Dict, List

import numpy as np
import pandas as pd

from .agent_base import Agent


class TechnicalAgent(Agent):
    """Agent that produces signals based on moving‑average crossovers."""

    def __init__(self, short_window: int = 5, long_window: int = 20) -> None:
        super().__init__(name="TechnicalAgent")
        if short_window >= long_window:
            raise ValueError("short_window must be less than long_window")
        self.short_window = short_window
        self.long_window = long_window

    def act(self, prices: List[float]) -> Dict[str, Any]:
        """Compute moving‑average crossover signal for the latest day.

        Args:
            prices: A list of historical closing prices up to the current day.

        Returns:
            A dictionary with keys:
            * 'technical_signal': +1 (bullish), -1 (bearish) or 0 (no signal)
            * 'short_ma': latest short‑term moving average
            * 'long_ma': latest long‑term moving average
        """
        series = pd.Series(prices)
        if len(series) < self.long_window + 1:
            # Not enough data to compute both MAs; no signal
            return {"technical_signal": 0, "short_ma": np.nan, "long_ma": np.nan}
        short_ma = series.rolling(window=self.short_window).mean()
        long_ma = series.rolling(window=self.long_window).mean()
        # Compute signals: compare last two values
        prev_short, curr_short = short_ma.iloc[-2], short_ma.iloc[-1]
        prev_long, curr_long = long_ma.iloc[-2], long_ma.iloc[-1]
        if np.isnan(curr_short) or np.isnan(curr_long):
            signal = 0
        elif prev_short <= prev_long and curr_short > curr_long:
            signal = 1  # Bullish crossover
        elif prev_short >= prev_long and curr_short < curr_long:
            signal = -1  # Bearish crossover
        else:
            signal = 0
        return {
            "technical_signal": int(signal),
            "short_ma": float(curr_short),
            "long_ma": float(curr_long),
        }
