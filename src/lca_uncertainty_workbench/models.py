from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(slots=True)
class InventoryComponent:
    component: str
    amount_mean: float
    amount_unit: str
    amount_pedigree: int
    ef_mean: float
    ef_unit: str
    ef_pedigree: int
    result_unit: str
    source: str | None = None

    @classmethod
    def from_dict(cls, row: dict[str, Any]) -> "InventoryComponent":
        return cls(
            component=str(row["component"]).strip(),
            amount_mean=float(row["amount_mean"]),
            amount_unit=str(row["amount_unit"]).strip(),
            amount_pedigree=int(row["amount_pedigree"]),
            ef_mean=float(row["ef_mean"]),
            ef_unit=str(row["ef_unit"]).strip(),
            ef_pedigree=int(row["ef_pedigree"]),
            result_unit=str(row["result_unit"]).strip(),
            source=str(row.get("source", "")).strip() or None,
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
