# Odisha Millets Mission (OMM), Mayurbhanj: Statistical, ML and DL Analysis

Reproducible Python project for analysing beneficiary-level and block/Gram Panchayat-level Odisha Millets Mission records for Mayurbhanj, Odisha.

> **Data status:** Raw Excel workbooks are not included in this repository. Place authorised, de-identified source files in `data/raw/`. Do not publish beneficiary names, phone numbers, identity numbers, addresses or other personal information.

## Study workflow

1. **Data sources:** beneficiary list; Ragi block/GP table; non-Ragi block/GP table; Rabi 2023–24 coverage (16 blocks).
2. **Data preparation:** header normalisation, category standardisation, removal of worksheet total rows for analysis, reconciliation and feature engineering.
3. **Analysis:** descriptive statistics, Gini coefficient, Mann–Whitney U, Kruskal–Wallis, chi-square, Spearman correlation, K-means, PCA, supervised ML and MLP/autoencoder workflows.
4. **Evaluation:** statistical significance and effect sizes; silhouette score; cross-validated R², MAE/RMSE, ROC-AUC and accuracy as appropriate; permutation importance and error analysis.
5. **Outputs:** reproducible tables, figures, model metrics and documented limitations.

## Repository structure

```text
OMM-Mayurbhanj-ML-Analysis/
├── README.md
├── CITATION.cff
├── LICENSE
├── .gitignore
├── requirements.txt
├── config/
│   └── config.yaml
├── data/
│   ├── raw/
│   │   └── README.md
│   ├── processed/
│   │   └── README.md
│   └── external/
│       └── README.md
├── notebooks/
│   └── README.md
├── scripts/
│   ├── 00_check_environment.py
│   ├── 01_data_preparation.py
│   ├── 02_descriptive_statistics.py
│   ├── 03_statistical_tests.py
│   ├── 04_kmeans_pca.py
│   ├── 05_supervised_ml.py
│   ├── 06_mlp_autoencoder.py
│   ├── 07_model_evaluation.py
│   └── run_all.py
├── src/
│   └── omm_analysis/
│       ├── __init__.py
│       ├── io_utils.py
│       ├── preprocessing.py
│       ├── statistics.py
│       ├── clustering.py
│       ├── modelling.py
│       └── plotting.py
├── outputs/
│   ├── figures/
│   ├── tables/
│   ├── metrics/
│   └── predictions/
└── docs/
    ├── methodology.md
    └── data_dictionary_template.csv
```

## Requirements

- Python 3.10 or later
- Excel workbooks (`.xlsx` or `.xls`) supplied by the researcher
- The exact source column names and worksheet layout must be mapped before running the full analysis.

## Installation

```bash
git clone https://github.com/YOUR-USERNAME/OMM-Mayurbhanj-ML-Analysis.git
cd OMM-Mayurbhanj-ML-Analysis

python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Add the raw datasets

Copy the four authorised workbooks into `data/raw/`. Keep the original source files unchanged. Update `config/config.yaml` with the actual filenames and, after inspecting the workbooks, complete the column mappings in the analysis scripts.

Expected source categories:

| Source | Description stated in the study |
|---|---|
| Beneficiary list | 10,143 records |
| Ragi block/GP table | 2,931 rows |
| Non-Ragi block/GP table | 914 rows |
| Rabi 2023–24 coverage | 16 blocks |

These counts are validation expectations, not instructions to force the data to those sizes. Any difference must be reported and investigated.

## Run the workflow

Run each script in order after configuring the actual workbook names and column mappings:

```bash
python scripts/00_check_environment.py
python scripts/01_data_preparation.py
python scripts/02_descriptive_statistics.py
python scripts/03_statistical_tests.py
python scripts/04_kmeans_pca.py
python scripts/05_supervised_ml.py
python scripts/06_mlp_autoencoder.py
python scripts/07_model_evaluation.py
```

The starter scripts deliberately stop with clear instructions where source-specific column mappings are still required. They do not fabricate results or silently guess variable names.

## Methodological notes

- The manuscript describes K-means/PCA using eight block-level indicators across 16 blocks. Interpret cluster stability cautiously because the block-level sample is small.
- Use pipelines so imputation/scaling/encoding are fitted within each training fold, avoiding data leakage.
- For supervised predictions, retain the manuscript's three stated tasks and verify the target/predictor definitions against the final analysis dataset.
- Do not use crop-area variables to predict total area in Task 2 if the intended design excludes crop areas.
- Use out-of-fold predictions for cross-validated diagnostic plots.
- A classification ROC-AUC requires suitable class labels and predicted probabilities; report it only when valid.
- Do not describe a model as independently validated unless an independent test dataset or the stated independent checks were actually performed.
- Record package versions, random seeds, row counts and exclusions.

## Outputs

All generated outputs should be saved under `outputs/` and include:
- tables in CSV/XLSX;
- figures in PNG (600 dpi) and vector formats where appropriate;
- metrics and predictions with clear filenames;
- a run log documenting source files, dates, parameters and exclusions.

## Figure reproduction

Use the manuscript's original figure captions and figure numbering as the controlling specification. This repository template does not assume or invent figure contents. Complete `docs/methodology.md` and the figure-generation code after the manuscript and source workbooks have been checked side by side.

## Data availability and privacy

Do not commit restricted or personally identifiable beneficiary-level data to a public repository. If the data cannot legally or ethically be shared, publish code and an aggregated, anonymised example dataset only, and describe the access conditions in the manuscript/repository.

## Citation

Please cite the associated manuscript and the software/data sources as required. Update `CITATION.cff` with the final publication DOI, authors, year and title when available.
