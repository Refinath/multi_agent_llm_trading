#!/usr/bin/env python3
"""
Command‑line script to run the multi‑agent trading backtest.

This script loads a historical price series and corresponding dummy news,
instantiates the agents and simulator, runs the backtest through the
orchestrator and optionally plots the results.  Users can customise
parameters such as the initial capital, transaction fee and moving average
windows via command‑line arguments.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

from ..agents.sentiment_agent import SentimentAgent
from ..agents.technical_agent import TechnicalAgent
from ..agents.decision_agent import DecisionAgent
from ..data.data_loader import load_price_series, load_dummy_news
from ..simulator import TradeSimulator
from ..orchestrator import TradingOrchestrator


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run a multi‑agent trading backtest.")
    parser.add_argument(
        "--prices-file",
        type=str,
        required=True,
        help="CSV file containing 'Date' and 'Close' columns for the asset price series.",
    )
    parser.add_argument(
        "--initial-capital",
        type=float,
        default=10_000.0,
        help="Initial cash available at the start of the backtest.",
    )
    parser.add_argument(
        "--transaction-fee",
        type=float,
        default=1.0,
        help="Flat fee charged on each buy or sell transaction.",
    )
    parser.add_argument(
        "--short-window",
        type=int,
        default=5,
        help="Window length for the short‑term moving average.",
    )
    parser.add_argument(
        "--long-window",
        type=int,
        default=20,
        help="Window length for the long‑term moving average.",
    )
    parser.add_argument(
        "--output-file",
        type=str,
        default="results.csv",
        help="Path to save the backtest results CSV.",
    )
    parser.add_argument(
        "--plot",
        action="store_true",
        help="Plot portfolio value over time after running the backtest.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    # Load price data
    df = load_price_series(args.prices_file)
    prices = df["Close"].tolist()
    dates = df["Date"].tolist()
    # Generate dummy news (same length as price series)
    news = load_dummy_news(len(df))
    # Instantiate agents
    sentiment_agent = SentimentAgent()
    technical_agent = TechnicalAgent(short_window=args.short_window, long_window=args.long_window)
    decision_agent = DecisionAgent()
    # Instantiate simulator and orchestrator
    simulator = TradeSimulator(initial_capital=args.initial_capital, transaction_fee=args.transaction_fee)
    orchestrator = TradingOrchestrator(
        sentiment_agent=sentiment_agent,
        technical_agent=technical_agent,
        decision_agent=decision_agent,
        simulator=simulator,
    )
    # Run backtest
    results_df = orchestrator.run(dates=dates, prices=prices, news=news)
    # Save results
    results_path = Path(args.output_file)
    results_df.to_csv(results_path, index=False)
    # Print final portfolio value
    final_value = results_df["PortfolioValue"].iloc[-1]
    print(f"Final portfolio value: {final_value:.2f}")
    # Plot if requested
    if args.plot:
        try:
            from .visualize_results import plot_results
        except Exception as e:
            print(f"Could not import plot_results: {e}")
            return 1
        plot_results(results_df)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
