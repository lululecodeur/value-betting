# app.py
#
# Streamlit dashboard for monitoring value bets in real time.
#
# Responsibilities:
#   - Provide a single-page UI that auto-refreshes (st.rerun with a configurable
#     interval, e.g., every 60 s) to surface the latest value opportunities.
#   - Display a ranked table of current value bets with columns:
#       * Match (home vs away), kick-off time, competition
#       * Betclic odds vs Pinnacle no-vig fair odds
#       * Edge (EV %), fractional Kelly stake (% of bankroll)
#       * Model probability (Dixon-Coles) for cross-reference
#   - Show a bankroll tracker: starting bankroll input, running P&L chart,
#     ROI over time, and per-competition breakdown.
#   - Include a sidebar with user-configurable settings:
#       * Kelly fraction (default 0.25)
#       * Minimum edge filter (default 3%)
#       * Competitions to monitor
#       * Bankroll size
#   - Colour-code edge tiers (e.g., green > 7%, amber 3-7%) for quick scanning.
#   - Persist settled bet history to a local SQLite file so P&L survives restarts.
#   - Optionally send a desktop/browser notification (or Telegram message) when
#     a new high-edge opportunity is detected.
