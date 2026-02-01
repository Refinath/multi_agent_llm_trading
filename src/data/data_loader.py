"""
Utility functions to load or generate price data and dummy news for the
multi‑agent trading simulator.
"""

from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Tuple

import numpy as np
import pandas as pd


def load_price_series(file_path: str) -> pd.DataFrame:
    """Load a CSV file containing a price series.

    The CSV should have at least two columns: 'Date' (YYYY‑MM‑DD) and 'Close'.

    Args:
        file_path: Path to the CSV file.

    Returns:
        A pandas DataFrame indexed by date with a 'Close' column.
    """
    df = pd.read_csv(file_path, parse_dates=["Date"])
    df = df.sort_values("Date").reset_index(drop=True)
    return df


def generate_synthetic_prices(n_days: int = 100, start_price: float = 100.0) -> pd.DataFrame:
    """Generate a synthetic price series using a geometric random walk.

    Args:
        n_days: Number of days to simulate.
        start_price: Initial price.

    Returns:
        A DataFrame with 'Date' and 'Close' columns.
    """
    dates = [datetime.today().date() - timedelta(days=i) for i in range(n_days)][::-1]
    # Simulate daily returns from a normal distribution
    returns = np.random.normal(loc=0.001, scale=0.02, size=n_days)
    prices = [start_price]
    for r in returns[1:]:
        prices.append(prices[-1] * (1 + r))
    df = pd.DataFrame({"Date": dates, "Close": prices})
    return df


def load_dummy_news(n_days: int) -> List[str]:
    """Generate a list of dummy news snippets for each day.

    The news alternates between positive and negative headlines to drive the
    sentiment agent.

    Args:
        n_days: Number of news items to generate.

    Returns:
        A list of strings representing daily news.
    """
    positive_headlines = [
        "Company posts record profits as demand surges.",
        "Analysts upgrade the stock outlook due to strong fundamentals.",
        "Market rallies on positive economic data.",
        "New product launch receives rave reviews from consumers.",
    ]
    negative_headlines = [
        "Company faces regulatory investigation and shares slump.",
        "Market declines amid geopolitical tensions.",
        "Disappointing earnings lead to downgrade from analysts.",
        "Supply chain issues cause delays and cost overruns.",
    ]
    news = []
    for i in range(n_days):
        # Alternate positive and negative news
        if i % 2 == 0:
            news.append(np.random.choice(positive_headlines))
        else:
            news.append(np.random.choice(negative_headlines))
    return news
