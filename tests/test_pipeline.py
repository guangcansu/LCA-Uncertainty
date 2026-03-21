from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from lca_uncertainty_workbench.pedigree import pedigree_to_gsd
from lca_uncertainty_workbench.pipeline import simulate_inventory


class PedigreeTests(unittest.TestCase):
    def test_gsd_increases_with_worse_pedigree(self) -> None:
        self.assertLess(pedigree_to_gsd(1), pedigree_to_gsd(5))


class SimulationTests(unittest.TestCase):
    def test_simulate_inventory_returns_percentiles(self) -> None:
        csv_content = """component,amount_mean,amount_unit,amount_pedigree,ef_mean,ef_unit,ef_pedigree,result_unit,source
electricity,0.55,kWh/kg,2,0.72,kg CO2-eq/kWh,3,kg CO2-eq/kg,demo
natural_gas,2.8,MJ/kg,3,0.056,kg CO2-eq/MJ,2,kg CO2-eq/kg,demo
"""
        with tempfile.TemporaryDirectory() as tmpdir:
            inventory_path = Path(tmpdir) / "inventory.csv"
            inventory_path.write_text(csv_content, encoding="utf-8")
            result = simulate_inventory(inventory_path, iterations=250, seed=7)

        self.assertGreater(result["summary"]["p95"], result["summary"]["p05"])
        self.assertEqual(result["result_unit"], "kg CO2-eq/kg")
        self.assertTrue(result["sensitivity"])


if __name__ == "__main__":
    unittest.main()
