# LCA-Uncertainty-Workbench Whitepaper

## Title

**LCA-Uncertainty-Workbench: A Lightweight Open-Source Toolkit for Uncertainty Propagation and Sensitivity Analysis in Life Cycle Assessment**

## Abstract

Life cycle assessment (LCA) is widely used to support environmental decision-making, yet many studies continue to present deterministic results despite uncertain foreground data, incomplete background inventories, and proxy assumptions. `LCA-Uncertainty-Workbench` is an open-source toolkit that makes uncertainty handling more explicit and reproducible. The repository provides pedigree-based parameterization, lognormal sampling, Monte Carlo propagation, and rank-based sensitivity analysis using a dependency-light implementation suitable for rapid adaptation. The project is designed as a bridge between harmonized LCI evidence and downstream modeling or reporting workflows.

## Motivation

Recent literature makes three points especially clear:

1. uncertainty in LCA remains a major source of weak confidence in results;
2. emerging technologies frequently lack robust uncertainty documentation;
3. sensitivity and uncertainty analysis are still inconsistently applied across studies.

This repository addresses those gaps by offering a transparent starting point for parameterized, simulation-based LCA uncertainty workflows.

## Project introduction

`LCA-Uncertainty-Workbench` includes:

- an input schema for uncertain inventory components
- pedigree-to-geometric-standard-deviation mapping
- Monte Carlo propagation for component-level impact contributions
- summary statistics and confidence intervals
- rank-based screening of dominant uncertainty drivers

The current implementation assumes independent parameters and positive-valued lognormal sampling for most inventory variables. This makes it intentionally simple, interpretable, and suitable for extension.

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
