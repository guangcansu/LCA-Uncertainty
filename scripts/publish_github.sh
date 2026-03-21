#!/bin/sh
set -eu

REPO="guangcansu/LCA-Uncertainty"

PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m lca_uncertainty_workbench simulate \
  --inventory examples/steel_route_inventory.csv \
  --iterations 200 \
  --seed 42 \
  --output examples/steel_route_results.json

if gh repo view "$REPO" >/dev/null 2>&1; then
  if git remote get-url origin >/dev/null 2>&1; then
    git remote set-url origin "https://github.com/$REPO.git"
  else
    git remote add origin "https://github.com/$REPO.git"
  fi
  git push -u origin main
else
  gh repo create "$REPO" \
    --public \
    --description "Open-source uncertainty propagation and sensitivity analysis for LCA inventories." \
    --source=. \
    --remote=origin \
    --push
fi
