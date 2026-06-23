# dixon_coles.py
#
# Implements the Dixon-Coles (1997) bivariate Poisson model for football match outcome prediction.
#
# Responsibilities:
#   - Ingest historical match results (home team, away team, score) to calibrate
#     attack and defense strength parameters for each team via MLE.
#   - Apply the Dixon-Coles low-score correction factor (rho) that adjusts probabilities
#     for 0-0, 1-0, 0-1, and 1-1 scorelines, which the basic Poisson model underestimates.
#   - Incorporate a time-decay weighting function so that recent matches influence
#     parameter estimates more than older ones (half-life configurable).
#   - Expose a predict(home_team, away_team) method that returns a full scoreline
#     probability matrix (e.g., 10x10) and aggregated 1X2 probabilities (home win,
#     draw, away win).
#   - Provide a fit() method that runs the scipy optimization routine to estimate
#     all team-level and global parameters (home advantage, rho).
#
# Key references:
#   Dixon, M. J., & Coles, S. G. (1997). Modelling association football scores and
#   inefficiencies in the football betting market. Applied Statistics, 46(2), 265-280.
