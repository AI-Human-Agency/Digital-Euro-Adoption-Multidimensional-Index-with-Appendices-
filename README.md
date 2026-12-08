# Digital Euro Comparative Adoption Readiness Index

**Antoine Cerqueira Da Costa** · B.A. dissertation in Political Science, European School of Political and Social Sciences (ESPOL), Lille Catholic University · Supervisor: Raymond Boadi Frempong · April 2025

This repository contains the dissertation *Digital Euro Adoption: Building a Multidimensional Index to Measure Comparative Adoption Readiness Across the Eurozone*, together with its appendices, data, figures, and a script that recomputes the index.

The index measures how ready each of the 20 Eurozone members is to adopt the digital euro, relative to the others. It combines 17 variables in four dimensions: Digital Readiness and Capabilities (D1), Access and Infrastructure (D2), Digital Behavior and Preferences (D3), and Security and Trust (D4). Indicators are min–max normalized to a 1–100 scale, averaged with equal weights within and across dimensions, and tested for robustness with geometric aggregation and a Monte Carlo simulation of the weights.

**[Read the paper →](PAPER.md)**

![Digital euro adoption readiness index scores](figures/figure-02.png)

## Repository contents

| Path | Content |
|:--|:--|
| [`PAPER.md`](PAPER.md) | Full text: abstract, Sections 1–6, references |
| [`appendix/A-tables.md`](appendix/A-tables.md) | Appendix A: variable selection, data verification criteria, dataset verification |
| [`appendix/B-equations.md`](appendix/B-equations.md) | Appendix B: worked examples of normalization, weighting, and aggregation |
| [`data/`](data/README.md) | Appendix C: raw data for each indicator and the processed (normalized) data, as CSV |
| [`appendix/D-visual-representations.md`](appendix/D-visual-representations.md) | Appendix D: sub-index profile of each Eurozone member |
| [`figures/`](figures/) | All figures in the paper |
| [`scripts/compute_index.py`](scripts/compute_index.py) | Recomputes dimension scores and final index scores from the normalized data |
| [`CITATION.cff`](CITATION.cff) | Citation metadata |

## Reproducing the index

Python 3.8 or later, standard library only:

```bash
python scripts/compute_index.py
```

The script reads `data/processed/normalized_indicators.csv`, computes the four dimension scores (Equation 2), the final index score by arithmetic mean (Equation 3) and by geometric mean (Equation 4), and writes them with rankings to `output/computed_scores.csv`.

## Data sources

The index uses publicly available data only: the European Commission's Digital Economy and Society Index (DESI 2022) and Eurobarometer surveys 509, 518, and 525; the European Central Bank's SPACE 2022 study and statistical data (SSI, SUP); the World Bank's Global Findex 2021; the ITU Global Cybersecurity Index 2024; Asllani et al. (2022) on informal economies; Theal and Dvorak (2024) on digital financial inclusivity; Rodríguez-Pose et al. (2023) on Eurosceptic voting; and Eurostat GDP data. Full references are in the [paper](PAPER.md#references) and file-by-file sources in [`data/README.md`](data/README.md).

## How to cite

> Cerqueira Da Costa, A. (2025). *Digital euro adoption: Building a multidimensional index to measure comparative adoption readiness across the Eurozone* [Bachelor's dissertation, European School of Political and Social Sciences, Lille Catholic University].

GitHub also offers a citation from [`CITATION.cff`](CITATION.cff) under "Cite this repository".
