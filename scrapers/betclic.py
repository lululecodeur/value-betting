# betclic.py
#
# Scrapes live and pre-match football odds from Betclic's internal JSON API.
#
# Responsibilities:
#   - Authenticate / manage session cookies or headers required by Betclic's
#     undocumented internal API (reverse-engineered from browser network traffic).
#   - Fetch the list of available football markets for a given sport/competition
#     (e.g., Ligue 1, Premier League, Champions League).
#   - Parse the JSON response structure to extract:
#       * Match identifiers (teams, kick-off time, Betclic event ID)
#       * 1X2 decimal odds for each outcome
#       * Asian handicap and over/under lines if available
#   - Normalise team names to a canonical format shared across scrapers
#     (e.g., "Paris SG" → "PSG") using a name-mapping lookup table.
#   - Return a list of standardised Opportunity dicts/dataclasses so that the
#     edge calculator can consume data from any scraper without format changes.
#   - Handle rate-limiting, retries, and transient network errors gracefully.
#
# Note: relies on endpoints observed via DevTools — these may break if Betclic
# changes its API. Update BASE_URL and payload schema accordingly when that happens.
