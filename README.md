# LCA-Uncertainty-Workbench

`LCA-Uncertainty-Workbench` is a lightweight, research-oriented toolkit for uncertainty propagation and sensitivity analysis in life cycle assessment (LCA).

It is designed for the stage where practitioners already have an inventory model, but still need to answer:

- Which parameters dominate result uncertainty?
- How should pedigree scores be converted into parameter distributions?
- How unstable is the final result under plausible input variation?
- Where should data collection effort be focused first?

## Paper

- Whitepaper: [paper/whitepaper.md](paper/whitepaper.md)
- Bibliography: [paper/references.bib](paper/references.bib)
- Citation metadata: [CITATION.cff](CITATION.cff)

## Motivation

Recent reviews show that uncertainty remains one of the main barriers to reliable and decision-relevant LCA. In practice, many studies still report single-point results, even when the underlying data are sparse, estimated, or low-representativeness proxies. This repository turns uncertainty handling into an explicit and reproducible workflow.

## Features

- pedigree-to-distribution mapping
- lognormal sampling for positive LCI parameters
- Monte Carlo uncertainty propagation
- percentile-based result summaries
- simple rank-based sensitivity analysis
- machine-readable JSON output
- zero third-party runtime dependencies

## Repository layout

```text
LCA-Uncertainty-Workbench/
├── CITATION.cff
├── docs/
│   └── research_brief.md
├── examples/
│   └── steel_route_inventory.csv
├── paper/
│   ├── references.bib
│   └── whitepaper.md
├── src/lca_uncertainty_workbench/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── models.py
│   ├── pedigree.py
│   ├── pipeline.py
│   └── sensitivity.py
├── tests/
│   └── test_pipeline.py
├── LICENSE
├── pyproject.toml
└── README.md
```

## Quick start

```bash
cd /Users/alex/Documents/Codex/LCA-Uncertainty-Workbench
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

Run the example:

```bash
lca-uncertainty simulate \
  --inventory examples/steel_route_inventory.csv \
  --iterations 2000 \
  --seed 42 \
  --output examples/steel_route_results.json
```

## Example output

The simulator produces:

- mean, standard deviation, coefficient of variation
- p5 / p50 / p95 summary statistics
- ranked component sensitivity scores
- component-level uncertainty metadata

## Why this repo matters

This repository complements:

- `LCA-Harmonizer`, which standardizes evidence
- `dynlca`, which addresses time-varying calculations
- downstream Brightway/openLCA studies, which often still need transparent uncertainty scaffolding

## Verification

```bash
cd /Users/alex/Documents/Codex/LCA-Uncertainty-Workbench
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## License

MIT
