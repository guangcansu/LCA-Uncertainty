from __future__ import annotations

import argparse

from .pipeline import render_summary, save_json, simulate_inventory


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lca-uncertainty",
        description="Uncertainty propagation and sensitivity analysis for LCA inventories.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    simulate = subparsers.add_parser("simulate", help="Run Monte Carlo simulation.")
    simulate.add_argument("--inventory", required=True, help="Path to uncertain inventory CSV.")
    simulate.add_argument("--iterations", type=int, default=1000, help="Number of Monte Carlo iterations.")
    simulate.add_argument("--seed", type=int, default=42, help="Random seed.")
    simulate.add_argument("--output", help="Optional JSON output path.")

    return parser


def main() -> None:
    parser = _build_parser()
    args = parser.parse_args()

    if args.command == "simulate":
        result = simulate_inventory(
            inventory_path=args.inventory,
            iterations=args.iterations,
            seed=args.seed,
        )
        print(render_summary(result))
        if args.output:
            save_json(result, args.output)
            print(f"Saved results to {args.output}")
