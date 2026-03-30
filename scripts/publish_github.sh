#!/bin/sh
set -eu

REPO="guangcansu/LCA-Uncertainty"
REMOTE_URL="https://github.com/$REPO.git"

set_origin() {
  if git remote get-url origin >/dev/null 2>&1; then
    git remote set-url origin "$REMOTE_URL"
  else
    git remote add origin "$REMOTE_URL"
  fi
}

PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m lca_uncertainty_workbench simulate \
  --inventory examples/steel_route_inventory.csv \
  --iterations 200 \
  --seed 42 \
  --output examples/steel_route_results.json

if gh repo view "$REPO" >/dev/null 2>&1; then
  set_origin
  git push -u origin main
else
  gh repo create "$REPO" \
    --public \
    --description "Open-source uncertainty propagation and sensitivity analysis for LCA inventories."
  set_origin
  git push -u origin main
fi
