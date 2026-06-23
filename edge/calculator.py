# calculator.py
#
# Computes the edge of a bet and recommends stake size via fractional Kelly.
#
# Responsibilities:
#   - Accept a "true" probability estimate (from Pinnacle no-vig lines or the
#     Dixon-Coles model) and the decimal odds offered by the soft book (Betclic).
#   - Calculate the Expected Value (EV):
#       EV = (decimal_odds - 1) * p_true - (1 - p_true)
#   - Calculate the raw Kelly fraction:
#       f* = (p_true * decimal_odds - 1) / (decimal_odds - 1)
#   - Apply a fractional Kelly multiplier (default 0.25) to reduce variance and
#     account for model uncertainty — this is the recommended stake as a fraction
#     of the current bankroll.
#   - Filter bets below a configurable minimum edge threshold (e.g., EV > 3%)
#     to ignore near-zero-edge noise.
#   - Expose a rank_opportunities(opportunities) function that takes a list of
#     matched Betclic/Pinnacle pairs, scores each by EV, and returns them sorted
#     best-first.
#   - Log every evaluated opportunity (even rejected ones) for audit and
#     model backtesting purposes.
