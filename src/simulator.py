"""
Simulation and portfolio management utilities for the multi‑agent LLM trading project.

The `TradeSimulator` class encapsulates a simple portfolio with cash and a
single asset.  It executes buy, sell and hold actions, updates cash and
position counts, and calculates portfolio value.  Trades incur a flat
transaction fee (which can represent commissions or slippage).  The
simulator does **not** connect to any live broker or exchange; it only
operates on historical data and is designed for educational demonstrations.
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Dict


@dataclass
class PortfolioState:
    """Dataclass capturing the state of the portfolio at a given time."""

    cash: float
    shares: int
    price: float

    @property
    def value(self) -> float:
        """Total portfolio value = cash + shares * current price."""
        return self.cash + self.shares * self.price


class TradeSimulator:
    """Simple trading simulator that handles buy, sell and hold actions.

    Attributes:
        cash: Available capital.
        shares: Number of shares currently held.
        transaction_fee: Flat fee charged per transaction (applied on both
            buy and sell orders).  Represented in the same currency units as
            `cash` and `price`.

    The simulator does not account for fractional shares or leverage and
    executes at the closing price for each trading day.  If insufficient
    capital is available to buy, or no shares are available to sell, the
    corresponding action will be skipped silently.
    """

    def __init__(self, initial_capital: float, transaction_fee: float = 0.0) -> None:
        self.cash = float(initial_capital)
        self.shares = 0
        self.transaction_fee = float(transaction_fee)

    def execute(self, action: str, price: float) -> None:
        """Execute a buy, sell or hold action at the given price.

        Args:
            action: One of 'BUY', 'SELL' or 'HOLD'.  Case‑insensitive.
            price: The asset price at which to execute the trade.
        """
        action = action.upper()
        if action == "BUY":
            total_cost = price + self.transaction_fee
            if self.cash >= total_cost:
                self.cash -= total_cost
                self.shares += 1
        elif action == "SELL":
            if self.shares > 0:
                self.cash += price - self.transaction_fee
                self.shares -= 1
        # HOLD does nothing

    def get_state(self, price: float) -> PortfolioState:
        """Return the current portfolio state at the given price."""
        return PortfolioState(cash=self.cash, shares=self.shares, price=price)

    def as_dict(self, price: float) -> Dict[str, float | int]:
        """Return the current portfolio state as a dictionary for logging."""
        state = self.get_state(price)
        d = asdict(state)
        d["portfolio_value"] = state.value
        return d
