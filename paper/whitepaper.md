# LCA-Uncertainty Whitepaper

## Title

**LCA-Uncertainty: A Lightweight Open-Source Toolkit for Uncertainty Propagation and Sensitivity Analysis in Life Cycle Assessment**

## Series context

`LCA-Uncertainty` is part of the **Open LCA Systems Series**, a coordinated set of open-source research repositories:

- `LCA-Harmonizer` for evidence cleanup and comparability
- `LCA-Uncertainty` for uncertainty propagation and confidence analysis
- `GIS-LCA` for geography-aware factor selection and fallback logic
- `LCA-Benchmark` for evaluating AI-assisted LCA workflows

Within that stack, `LCA-Uncertainty` is the repository that asks how stable a reported result really is.

## Abstract

Life cycle assessment (LCA) is widely used to support environmental decision-making, yet many studies continue to present deterministic results despite uncertain foreground data, incomplete background inventories, and proxy assumptions. `LCA-Uncertainty` is an open-source toolkit that makes uncertainty handling more explicit and reproducible. The repository provides pedigree-based parameterization, lognormal sampling, Monte Carlo propagation, and rank-based sensitivity analysis using a dependency-light implementation suitable for rapid adaptation. The project is designed as a bridge between harmonized LCI evidence and downstream modeling or reporting workflows.

## Motivation

Recent literature makes three points especially clear:

1. uncertainty in LCA remains a major source of weak confidence in results;
2. emerging technologies frequently lack robust uncertainty documentation;
3. sensitivity and uncertainty analysis are still inconsistently applied across studies.

This repository addresses those gaps by offering a transparent starting point for parameterized, simulation-based LCA uncertainty workflows.

## Repository role in the series

The Open LCA Systems Series is intentionally modular:

- `LCA-Harmonizer` answers: *Is this evidence clean enough to use?*
- `LCA-Uncertainty` answers: *How stable is the result under uncertain inputs?*
- `GIS-LCA` answers: *What changes when geography matters?*
- `LCA-Benchmark` answers: *How should AI support for these tasks be evaluated?*

`LCA-Uncertainty` is the layer that turns uncertain assumptions into explicit distributions and ranked drivers.

## Project introduction

`LCA-Uncertainty` includes:

- an input schema for uncertain inventory components
- pedigree-to-geometric-standard-deviation mapping
- Monte Carlo propagation for component-level impact contributions
- summary statistics and confidence intervals
- rank-based screening of dominant uncertainty drivers

The current implementation assumes independent parameters and positive-valued lognormal sampling for most inventory variables. This makes it intentionally simple, interpretable, and suitable for extension.

## Interfaces with sibling repositories

- `LCA-Harmonizer` can provide cleaner, more structured evidence before uncertainty propagation.
- `GIS-LCA` can regionalize inventory terms whose uncertainty depends on geography.
- `LCA-Benchmark` can evaluate AI systems that generate or recommend uncertain inputs.

## Target users

- LCA researchers who need a transparent uncertainty layer
- students learning LCA uncertainty concepts
- reviewers who want reproducible uncertainty pipelines
- teams building larger LCA automation workflows

## Future work

- correlation structures
- prospective and scenario-aware uncertainty
- global sensitivity methods
- sector-specific uncertainty templates
- direct integration with harmonized evidence layers

## References

The bibliography for this project is maintained in [references.bib](references.bib).
