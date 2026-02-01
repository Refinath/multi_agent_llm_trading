"""
SentimentAgent uses a pre‑trained language model to analyse text and produce a
sentiment label and score.  It wraps Hugging Face's `transformers` sentiment
analysis pipeline.  The agent classifies input news or social media snippets as
positive or negative, which serves as a cue for the DecisionAgent.

The TradingAgents framework includes a Sentiment Analyst role that analyses
social media and public sentiment to gauge short‑term market mood【839817241436247†L337-L343】.  This
agent emulates that behaviour using an open model.
"""

from __future__ import annotations

from typing import Any, Dict

import numpy as np

try:
    from transformers import pipeline
except ImportError:
    pipeline = None  # type: ignore

from .agent_base import Agent


class SentimentAgent(Agent):
    """Agent that classifies news snippets into positive or negative sentiment."""

    def __init__(self, model_name: str = "distilbert-base-uncased-finetuned-sst-2-english") -> None:
        super().__init__(name="SentimentAgent")
        self.model_name = model_name
        # Lazy loading of pipeline to speed up instantiation
        self._classifier = None

    def _load_classifier(self) -> None:
        """Lazily load the Hugging Face sentiment analysis pipeline.

        If the transformers library is unavailable or the model fails to load,
        the classifier remains `None`, and the agent will fall back to a random
        sentiment output.  This avoids raising an exception when running in
        environments without optional dependencies.
        """
        if pipeline is None:
            # Leave _classifier as None; fallback will be used in act().
            return
        if self._classifier is None:
            try:
                self._classifier = pipeline("sentiment-analysis", model=self.model_name)
            except Exception:
                self._classifier = None

    def act(self, text: str) -> Dict[str, Any]:
        """Classify the sentiment of the input text.

        Args:
            text: A string containing news or social media content.

        Returns:
            A dictionary with keys:
            * 'sentiment_label': 'POSITIVE' or 'NEGATIVE'
            * 'sentiment_score': +1 for positive, -1 for negative, 0 for neutral
            * 'raw_output': raw model output
        """
        self._load_classifier()
        try:
            outputs = self._classifier(text, truncation=True)
        except Exception:
            # In case of model loading issues, fallback to random sentiment
            label = np.random.choice(["POSITIVE", "NEGATIVE"])
            return {
                "sentiment_label": label,
                "sentiment_score": 1 if label == "POSITIVE" else -1,
                "raw_output": None,
            }
        label = outputs[0]["label"].upper() if outputs else "NEUTRAL"
        # Map to numeric score
        if label.startswith("POS"):
            score = 1
        elif label.startswith("NEG"):
            score = -1
        else:
            score = 0
        return {
            "sentiment_label": label,
            "sentiment_score": score,
            "raw_output": outputs,
        }
