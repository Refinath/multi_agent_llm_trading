"""
Coordinator for the multi‑agent trading simulation.

The `TradingOrchestrator` manages interactions between the agents and the
`TradeSimulator`.  It iterates over a sequence of dates, prices and news
headlines, invokes the appropriate agent for each role, and executes trades
based on the `DecisionAgent`'s recommendation.  Results are accumulated
into a pandas DataFrame for analysis and visualisation.

This orchestrator is intentionally simple; real multi‑agent frameworks
often include complex memory modules, debate protocols and risk management
subsystems【893537029422041†L55-L67】.  Our goal here is to demonstrate the
concept of role specialisation and collaboration among agents in a small‑
scale simulation.
"""

from __future__ import annotations

from typing import Iterable, List, Dict

import pandas as pd

from .agents.sentiment_agent import SentimentAgent
from .agents.technical_agent import TechnicalAgent
from .agents.decision_agent import DecisionAgent
from .simulator import TradeSimulator


class TradingOrchestrator:
    """Orchestrates the sequence of agent actions and trade execution."""

    def __init__(
        self,
        sentiment_agent: SentimentAgent,
        technical_agent: TechnicalAgent,
        decision_agent: DecisionAgent,
        simulator: TradeSimulator,
    ) -> None:
        self.sentiment_agent = sentiment_agent
        self.technical_agent = technical_agent
        self.decision_agent = decision_agent
        self.simulator = simulator

    def run(
        self, dates: Iterable, prices: Iterable[float], news: Iterable[str]
    ) -> pd.DataFrame:
        """Run a backtest over the provided data.

        Args:
            dates: An iterable of date objects or strings.
            prices: An iterable of closing prices corresponding to each date.
            news: An iterable of news snippets for each date.

        Returns:
            A pandas DataFrame containing the log of each day's state and
            signals, with columns: 'Date', 'Price', 'SentimentLabel',
            'SentimentScore', 'TechnicalSignal', 'Action', 'Shares', 'Cash',
            'PortfolioValue'.
        """
        results: List[Dict[str, object]] = []
        price_history: List[float] = []
        for date, price, headline in zip(dates, prices, news):
            # Append current price to history for technical agent
            price_history.append(price)
            # Sentiment analysis
            sentiment_output = self.sentiment_agent.act(text=headline)
            sentiment_label = sentiment_output.get("sentiment_label", "NEUTRAL")
            sentiment_score = sentiment_output.get("sentiment_score", 0)
            # Technical analysis
            technical_output = self.technical_agent.act(prices=price_history)
            technical_signal = technical_output.get("technical_signal", 0)
            # Decision
            decision_output = self.decision_agent.act(
                sentiment_label=sentiment_label,
                sentiment_score=sentiment_score,
                technical_signal=technical_signal,
            )
            action = decision_output.get("action", "HOLD")
            # Execute trade
            self.simulator.execute(action=action, price=price)
            # Record state
            state = self.simulator.as_dict(price=price)
            results.append(
                {
                    "Date": date,
                    "Price": price,
                    "News": headline,
                    "SentimentLabel": sentiment_label,
                    "SentimentScore": sentiment_score,
                    "TechnicalSignal": technical_signal,
                    "Action": action,
                    "Shares": state["shares"],
                    "Cash": state["cash"],
                    "PortfolioValue": state["portfolio_value"],
                }
            )
        df = pd.DataFrame(results)
        return df
