<p align="center">
  <img src="assets/logo.svg" alt="LCA-Uncertainty logo" width="124">
</p>

# 📈 LCA-Uncertainty — Stress-Test LCA Results

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-research%20prototype-orange.svg)](paper/whitepaper.md)
[![Series](https://img.shields.io/badge/series-open%20LCA%20systems-0f766e.svg)](https://github.com/guangcansu)

> **Because a single-point LCA result is often hiding a much wider story.**

Many LCA studies still report one deterministic number even when the inputs are proxies, sparse measurements, or low-confidence assumptions.

**LCA-Uncertainty** is the confidence layer in the **Open LCA Systems Series**. It turns hidden variability into something visible: parameter distributions, Monte Carlo propagation, percentile summaries, and ranked sensitivity drivers that tell you where the result is fragile.

---

## 🧬 Open LCA Systems Series

This repository is one part of a four-project research stack:

| Repository | Role in the stack |
|------------|-------------------|
| [LCA-Harmonizer](https://github.com/guangcansu/LCA-Harmonizer) | Normalize and audit extracted evidence |
| [LCA-Uncertainty](https://github.com/guangcansu/LCA-Uncertainty) | Quantify confidence, variability, and dominant uncertainty drivers |
| [GIS-LCA](https://github.com/guangcansu/GIS-LCA) | Add geography-aware factor selection and fallback logic |
| [LCA-Benchmark](https://github.com/guangcansu/LCA-Benchmark) | Evaluate AI-assisted LCA extraction and recommendation workflows |

Series view:

`extract -> harmonize -> quantify confidence -> regionalize -> evaluate AI support`

---

## ✨ Key Features

| Feature | What it does |
|---------|--------------|
| Pedigree mapping | Converts pedigree scores into geometric standard deviations |
| Lognormal sampling | Samples uncertain positive-valued inventory terms |
| Monte Carlo propagation | Simulates full result distributions from uncertain components |
| Percentile summaries | Reports p05, p50, p95, mean, standard deviation, and CV |
| Sensitivity ranking | Shows which components dominate output uncertainty |
| JSON outputs | Saves machine-readable result reports for later reuse |

---

## 🚀 Quick Start

```bash
cd /Users/alex/Documents/Codex/LCA-Uncertainty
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

Release helper:

```bash
sh scripts/publish_github.sh
```

---

## 🔬 Why It Matters

This project is for the moment when you need to ask:

- Which inputs dominate uncertainty?
- Is my conclusion robust or just convenient?
- Which dataset should I improve first?
- How wide is the plausible result range?

Instead of saying "the footprint is 0.58", this repository helps you say:

**"the footprint centers around 0.58, spans this range, and is mostly driven by electricity uncertainty."**

---

## 📊 Example Output

The example CLI produces:

- mean result
- standard deviation
- coefficient of variation
- p05 / p50 / p95
- ranked sensitivity drivers

Example file:

- [examples/steel_route_results.json](examples/steel_route_results.json)

---

## 📄 Paper

- Whitepaper: [paper/whitepaper.md](paper/whitepaper.md)
- Bibliography: [paper/references.bib](paper/references.bib)
- Citation metadata: [CITATION.cff](CITATION.cff)

The paper frames this repository around current LCA uncertainty bottlenecks, including work by Tan et al. (2025), Martinez et al. (2024), Edelen and Ingwersen (2018), and pedigree-based uncertainty traditions in LCA.

---

## 🔗 Interfaces in the Series

- Upstream: `LCA-Harmonizer` provides cleaner, more comparable evidence
- Downstream: uncertainty reports can inform review, prioritization, and scenario work
- Related: `GIS-LCA` adds spatial specificity and `LCA-Benchmark` helps evaluate AI tools that generate candidate inputs

---

## 🗺️ Roadmap

- [x] Pedigree-to-GSD mapping
- [x] Monte Carlo propagation
- [x] Percentile summaries
- [x] Rank-based sensitivity screening
- [ ] Correlated sampling
- [ ] Scenario ensembles
- [ ] Sobol / Morris global sensitivity
- [ ] Direct adapter from `LCA-Harmonizer`

---

## ✅ Verification

```bash
cd /Users/alex/Documents/Codex/LCA-Uncertainty
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

---

## 📄 License

MIT
