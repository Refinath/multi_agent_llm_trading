# Multi‑Agent LLM Trading System

This repository implements a simple **multi‑agent stock trading simulator** using open large language models (LLMs).  Inspired by the TradingAgents research framework, it decomposes the trading workflow into specialized roles—sentiment analysis, technical analysis and decision making—to mirror the dynamics of a professional trading firm【947125083725678†L16-L23】【839817241436247†L318-L335】.  More broadly, modern multi‑agent LLM trading frameworks break down complex tasks across networks of specialised agents that collaboratively analyse numerical data and unstructured text to produce systematic trading actions【893537029422041†L55-L67】.  Our simplified agents communicate via structured data to decide whether to **buy**, **sell** or **hold** a single asset in a simulated environment.  **This project is for educational demonstration only and does not constitute financial advice【839817241436247†L327-L331】.**

## Background

Researchers recently proposed the **TradingAgents** framework, which uses multiple LLM‑powered agents to perform roles such as fundamental, sentiment and technical analysis, with researchers, traders and risk managers collaborating to make decisions【947125083725678†L16-L23】.  Multi‑agent LLM financial trading architectures decompose semantic interpretation, quantitative analysis, risk management and policy updates across specialised roles【893537029422041†L55-L67】.  Assigning specialised roles allows complex trading objectives to be broken down into manageable tasks【839817241436247†L318-L335】.  Our simplified system follows a similar philosophy with three core agents:

1. **Sentiment Agent** – analyses textual news or social media snippets to gauge short‑term market mood【839817241436247†L337-L343】 using an LLM for sentiment classification.
2. **Technical Agent** – computes moving‑average crossover signals.  A moving‑average crossover occurs when a short‑term moving average crosses a long‑term moving average; traders use this indicator to identify potential entry or exit points【312451502789960†L124-L144】.
3. **Decision Agent** – combines the sentiment and technical signals using an LLM to produce a buy/sell/hold recommendation.

These agents communicate via structured data rather than unstructured dialogue, similar to the communication protocol described in TradingAgents, which emphasises efficiency and context preservation【947125083725678†L129-L140】.

## Repository Structure

```
multi_agent_llm_trading/
├── README.md              ← Overview of the project and instructions (this file).
├── requirements.txt       ← Python dependencies.
├── setup.py               ← Optional packaging file.
└── src/
    ├── __init__.py
    ├── agents/
    │   ├── __init__.py
    │   ├── agent_base.py         ← Base class for all agents.
    │   ├── sentiment_agent.py    ← Uses an open LLM for sentiment analysis.
    │   ├── technical_agent.py    ← Computes moving‑average crossover signals.
    │   └── decision_agent.py     ← Uses an LLM and simple rules to decide trades.
    ├── data/
    │   ├── __init__.py
    │   ├── data_loader.py        ← Loads or generates synthetic price data and dummy news.
    │   └── sample_prices.csv     ← Example price series for demonstration.
    ├── simulator.py        ← Simple trading simulator and portfolio tracker.
    ├── orchestrator.py     ← Coordinates agents, simulates backtesting and logs results.
    └── scripts/
        ├── run_backtest.py       ← Command‑line script to run the trading simulation.
        └── visualize_results.py  ← Script to plot portfolio value over time.
```

## Installation

Clone this repository and install the dependencies in a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

The project depends on [Hugging Face Transformers](https://huggingface.co/docs/transformers), [PyTorch](https://pytorch.org/), [pandas](https://pandas.pydata.org/) and [matplotlib](https://matplotlib.org/).  See `requirements.txt` for details.

## Running the Simulation

The `run_backtest.py` script orchestrates the agents over a historical price series and dummy news to simulate trading.  By default it uses the `sample_prices.csv` data provided in `src/data/`.

```bash
python src/scripts/run_backtest.py \
  --prices-file src/data/sample_prices.csv \
  --initial-capital 10000 \
  --transaction-fee 1.0 \
  --plot
```

During each trading day, the orchestrator loads the day's closing price and corresponding news snippet, then:

1. The **Sentiment Agent** uses a pre‑trained sentiment‑analysis pipeline (e.g. DistilBERT fine‑tuned on SST‑2) to classify the news as positive or negative.
2. The **Technical Agent** computes short‑ and long‑term moving averages (defaults: 5‑day and 20‑day) and produces a signal: +1 for a bullish crossover, –1 for a bearish crossover, 0 otherwise.
3. The **Decision Agent** prompts a generative LLM (e.g. GPT‑2) with the sentiment label and technical signal and uses simple pattern matching rules to map the generated text to a final action: buy, sell or hold.
4. The **Simulator** executes the trade, updates the portfolio and records daily capital and positions.

At the end of the backtest the script prints the final portfolio value and saves a CSV log.  The optional `--plot` flag calls `visualize_results.py` to produce a line chart of portfolio value over time.

## Important Disclaimer

This repository is for **research and educational purposes only**.  It demonstrates how agents powered by open LLMs can collaborate to perform a simulated trading task.  As noted by the authors of the TradingAgents framework, performance can vary widely depending on models, data quality and other factors, and the framework is **not intended as financial advice**【839817241436247†L327-L331】.  Use caution and do not deploy this system for real trading without extensive testing and risk management.

## References

* TradingAgents: Multi‑Agents LLM Financial Trading Framework – describes how specialized LLM agents (fundamental, sentiment, technical, researcher, trader, risk manager) collaborate in a simulated trading firm【947125083725678†L16-L23】【839817241436247†L318-L335】.
* Moving‑average crossover (Wikipedia) – explains that a crossover occurs when a short‑term moving average crosses a long‑term moving average and is used to signal potential trade entries or exits【312451502789960†L124-L144】.

## Contributing

Contributions are welcome!  Feel free to open issues or pull requests to add new agents, improve the simulator or integrate real data sources.