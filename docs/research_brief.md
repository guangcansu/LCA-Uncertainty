# Research Brief

## Problem

Uncertainty handling in LCA is often underdeveloped in day-to-day practice. Many studies rely on:

- sparse data with uncertain representativeness
- proxy datasets with weak uncertainty documentation
- limited sensitivity analysis
- single-point reporting despite large model uncertainty

## Why this repository

`LCA-Uncertainty-Workbench` aims to make uncertainty handling:

- explicit
- reproducible
- easy to audit
- easy to extend

## MVP scope

- pedigree-based geometric standard deviation mapping
- lognormal sampling
- Monte Carlo propagation
- rank-based sensitivity screening
- JSON output for downstream reporting

## Planned phase 2

- correlated parameter sampling
- scenario ensembles
- Sobol and Morris methods
- adapters for `LCA-Harmonizer`
- richer support for consequential and prospective LCA use cases
