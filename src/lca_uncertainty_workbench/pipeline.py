from __future__ import annotations

import csv
import json
import random
import statistics
from pathlib import Path
from typing import Any

from .models import InventoryComponent
from .pedigree import pedigree_to_gsd, sample_positive_lognormal
from .sensitivity import rank_correlation


def load_inventory(path: str | Path) -> list[InventoryComponent]:
    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        return [InventoryComponent.from_dict(row) for row in csv.DictReader(handle)]


def _percentile(values: list[float], q: float) -> float:
    ordered = sorted(values)
    if not ordered:
        return 0.0
    if len(ordered) == 1:
        return ordered[0]
    position = (len(ordered) - 1) * q
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    fraction = position - lower
    return ordered[lower] + (ordered[upper] - ordered[lower]) * fraction


def simulate_inventory(
    inventory_path: str | Path,
    iterations: int = 1000,
    seed: int = 42,
) -> dict[str, Any]:
    components = load_inventory(inventory_path)
    rng = random.Random(seed)
    totals: list[float] = []
    component_histories: dict[str, list[float]] = {component.component: [] for component in components}

    for _ in range(iterations):
        total = 0.0
        for component in components:
            amount = sample_positive_lognormal(component.amount_mean, component.amount_pedigree, rng)
            emission_factor = sample_positive_lognormal(component.ef_mean, component.ef_pedigree, rng)
            contribution = amount * emission_factor
            component_histories[component.component].append(contribution)
            total += contribution
        totals.append(total)

    total_mean = statistics.fmean(totals)
    total_sd = statistics.pstdev(totals) if len(totals) > 1 else 0.0
    sensitivity = []
    for component in components:
        history = component_histories[component.component]
        sensitivity.append(
            {
                "component": component.component,
                "rank_correlation": round(rank_correlation(history, totals), 4),
                "amount_pedigree": component.amount_pedigree,
                "ef_pedigree": component.ef_pedigree,
            }
        )
    sensitivity.sort(key=lambda item: abs(item["rank_correlation"]), reverse=True)

    result_unit = components[0].result_unit if components else "impact units"
    return {
        "inventory_path": str(inventory_path),
        "iterations": iterations,
        "seed": seed,
        "result_unit": result_unit,
        "summary": {
            "mean": round(total_mean, 6),
            "stdev": round(total_sd, 6),
            "coefficient_of_variation": round((total_sd / total_mean) if total_mean else 0.0, 6),
            "p05": round(_percentile(totals, 0.05), 6),
            "p50": round(_percentile(totals, 0.50), 6),
            "p95": round(_percentile(totals, 0.95), 6),
        },
        "components": [
            {
                **component.to_dict(),
                "amount_geometric_sd": pedigree_to_gsd(component.amount_pedigree),
                "ef_geometric_sd": pedigree_to_gsd(component.ef_pedigree),
            }
            for component in components
        ],
        "sensitivity": sensitivity,
    }


def save_json(data: dict[str, Any], output_path: str | Path) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, ensure_ascii=True)
        handle.write("\n")


def render_summary(result: dict[str, Any]) -> str:
    summary = result["summary"]
    lines = [
        f"Iterations: {result['iterations']}",
        f"Mean result: {summary['mean']} {result['result_unit']}",
        f"Std. dev.: {summary['stdev']} {result['result_unit']}",
        f"CV: {summary['coefficient_of_variation']}",
        f"P05 / P50 / P95: {summary['p05']} / {summary['p50']} / {summary['p95']} {result['result_unit']}",
        "Top sensitivity drivers:",
    ]
    lines.extend(
        f"- {item['component']}: rho={item['rank_correlation']}"
        for item in result["sensitivity"][:3]
    )
    return "\n".join(lines)
