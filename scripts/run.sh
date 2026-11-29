#!/usr/bin/env bash
# Runs on the GitHub runner after every push to scripts/.
# To refresh the market data first, uncomment the two fetch lines.
set -u
echo "python: $(python3 --version)"
echo "runner time (UTC): $(date -u)"
# python3 scripts/fetch.py
# python3 scripts/fetch_funding.py
cd scripts && python3 selftest.py && cd .. && python3 scripts/backtest.py
