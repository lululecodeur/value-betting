# Value Betting — Football Edge Finder

Identifies positive-EV football bets by comparing Betclic soft-book odds against sharp Pinnacle no-vig lines, cross-referenced with a Dixon-Coles probabilistic model.

## Project structure

```
value-betting/
├── model/
│   └── dixon_coles.py      # Bivariate Poisson model (Dixon-Coles 1997)
├── scrapers/
│   ├── betclic.py          # Live odds from Betclic internal JSON API
│   └── pinnacle.py         # Sharp reference odds via OddsPapi
├── edge/
│   └── calculator.py       # EV calculation + fractional Kelly sizing
├── dashboard/
│   └── app.py              # Streamlit real-time monitoring dashboard
├── requirements.txt
└── README.md
```

## Workflow

1. **Scrape** — `betclic.py` and `pinnacle.py` fetch current odds and normalise them to a shared schema.
2. **Model** — `dixon_coles.py` produces independent true-probability estimates from historical results.
3. **Edge** — `calculator.py` computes EV and Kelly stake for every matched opportunity.
4. **Monitor** — `dashboard/app.py` displays ranked bets, bankroll P&L, and settings in a live Streamlit UI.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # add your OddsAPI key
streamlit run dashboard/app.py
```

## Configuration

| Variable | Description |
|---|---|
| `ODDS_API_KEY` | API key for OddsPapi / The Odds API |
| `KELLY_FRACTION` | Fractional Kelly multiplier (default `0.25`) |
| `MIN_EDGE` | Minimum EV% to surface a bet (default `0.03`) |
| `BANKROLL` | Starting bankroll for stake calculations |

## Disclaimer

This tool is for research and educational purposes. Gambling involves financial risk. Always verify odds independently before placing any bet.
