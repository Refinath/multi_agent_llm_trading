"""Top‑level package for the Multi‑Agent LLM Trading project."""

# Expose key classes at package level
from .simulator import TradeSimulator
from .orchestrator import TradingOrchestrator

__all__ = ["TradeSimulator", "TradingOrchestrator"]
