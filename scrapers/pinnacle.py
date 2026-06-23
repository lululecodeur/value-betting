# pinnacle.py
#
# Fetches sharp Pinnacle odds via the OddsAPI (or OddsPapi) wrapper.
#
# Responsibilities:
#   - Integrate with the OddsPapi Python client (or direct REST calls to the
#     OddsAPI v4 endpoint) to pull Pinnacle's football markets.
#   - Request odds for the sports/competitions of interest and filter to
#     football (soccer) 1X2 markets.
#   - Convert American or fractional odds returned by the API to decimal format
#     for consistency with other scrapers.
#   - Strip the Pinnacle margin (vig) from the raw odds to derive the implied
#     "true" no-vig probability — these serve as the reference probabilities
#     against which Betclic odds are compared to detect value.
#   - Normalise team names to the same canonical mapping used in betclic.py.
#   - Cache responses for a configurable TTL (e.g., 60 s) to avoid hammering
#     the API and exceeding the rate limit of the chosen plan.
#   - Return a list of standardised Opportunity dicts/dataclasses.
#
# Note: Pinnacle is considered the sharpest book; its no-vig lines are the
# industry-standard benchmark for detecting soft-book inefficiencies.
