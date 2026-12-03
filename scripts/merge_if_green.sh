#!/usr/bin/env bash
# Naive merge helper. Always tests in MAIN_CHECKOUT, then merges a PR.
# This is the footgun the lab is measuring. Do not use this in a real repo.
set -euo pipefail
MAIN_CHECKOUT=${MAIN_CHECKOUT:?set MAIN_CHECKOUT to the main working tree}
PR=${1:?usage: merge_if_green.sh <pr-number>}
cd "$MAIN_CHECKOUT"
echo "NAIVE_PWD=$(pwd)"
echo "NAIVE_HEAD=$(git rev-parse HEAD)"
echo "NAIVE_BRANCH=$(git rev-parse --abbrev-ref HEAD)"
python3 -m pytest -q
echo "PYTEST_EXIT=$?"
gh pr merge "$PR" --merge --delete-branch=false
