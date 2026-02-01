#!/usr/bin/env python3
"""
Simple visualisation script for the trading backtest results.

This module defines a `plot_results` function that takes a pandas DataFrame
containing the daily backtest log and plots the portfolio value and asset
price over time.  The script can also be executed directly from the
command line to generate a chart from a CSV file.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def plot_results(df: pd.DataFrame, show: bool = True, save_path: str | None = None) -> None:
    """Plot portfolio value and asset price over time.

    Args:
        df: DataFrame with columns 'Date', 'Price' and 'PortfolioValue'.  The 'Date'
            column should be datetime or string convertible to datetime.
        show: Whether to display the plot interactively.  If running in a
            notebook or headless environment, set to False and specify
            `save_path` to write to file.
        save_path: Optional path to save the figure (e.g. 'plot.png').
    """
    dates = pd.to_datetime(df["Date"])
    price = df["Price"]
    portfolio = df["PortfolioValue"]
    fig, ax1 = plt.subplots(figsize=(10, 6))
    color_price = "tab:blue"
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Price", color=color_price)
    ax1.plot(dates, price, color=color_price, label="Price")
    ax1.tick_params(axis="y", labelcolor=color_price)
    # Secondary axis for portfolio value
    ax2 = ax1.twinx()
    color_port = "tab:orange"
    ax2.set_ylabel("Portfolio Value", color=color_port)
    ax2.plot(dates, portfolio, color=color_port, label="Portfolio Value")
    ax2.tick_params(axis="y", labelcolor=color_port)
    fig.tight_layout()
    if save_path:
        plt.savefig(save_path)
    if show:
        plt.show()
    plt.close(fig)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Plot trading backtest results from CSV.")
    parser.add_argument("csv_file", type=str, help="CSV file containing backtest results.")
    parser.add_argument(
        "--save", type=str, default=None, help="Path to save the plot.  If omitted, displays interactively."
    )
    args = parser.parse_args(argv)
    df = pd.read_csv(args.csv_file)
    plot_results(df, show=(args.save is None), save_path=args.save)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
