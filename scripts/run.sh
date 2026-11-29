#!/usr/bin/env bash
# Which step to run on the GitHub runner. Changed by each push.
set -u
echo "python: $(python3 --version)"
echo "runner time (UTC): $(date -u)"
python3 scripts/fetch_funding.py
