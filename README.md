# Non-Stationary Baselines in ICS Anomaly Detection — Analysis Pipeline

> Companion code and derived results for the manuscript **"Non-Stationary
> Baselines in Industrial Control System Anomaly Detection: A Measurement
> Study of the SWaT Testbed"** (Sayghe and Almaysari, 2026).

This repository contains the analysis pipeline, configuration, derived
per-tag drift tables, and figure-generation code for the paper. It does
**not** contain the raw SWaT historian or network captures, which are
distributed by iTrust under their own access conditions (see
[`docs/DATA_ACCESS.md`](docs/DATA_ACCESS.md)).

## What this repository is

Given two or more normal-operation captures from an ICS testbed, the
pipeline classifies historian tags by type, computes type-matched
between-capture statistical distances, anchors each distance against a
within-capture noise floor, and reports the resulting *drift ratio* per
tag. The procedure is described in §4 of the paper. SWaT is the worked
example; the pipeline is dataset-agnostic.

## What this repository is **not**

It is not a detector. It produces no intrusion-detection scores. The
output is a per-tag stability assessment intended as a *pre-evaluation*
step before training or benchmarking a detector.

## Quick start

```bash
# 1. Clone
git clone https://github.com/<USER>/swat-drift-study.git
cd swat-drift-study

# 2. Install dependencies (Python ≥ 3.10)
pip install -r requirements.txt

# 3. Obtain the raw SWaT captures from iTrust (see docs/DATA_ACCESS.md)
#    and place them under a directory of your choice, e.g. ./raw_data/

# 4. Edit config/config.yaml — at minimum set raw_data_root and out_root.

# 5. Run the pipeline
python -m code.pipeline --config config/config.yaml

# 6. Outputs land in results/ (CSV tables) and figures/ (PDF figures).
```

To reproduce the paper's tables and figures exactly, use the released
config under [`config/config.yaml`](config/config.yaml) without modification.

## Repository layout

```
.
├── code/                       # Analysis pipeline (Python)
│   ├── pipeline.py             # entry point; loads config and runs all steps
│   ├── preprocessing.py        # C3 truncation, warm-up removal, Bad Input handling
│   ├── tag_classification.py   # continuous / actuator / state / alarm taxonomy
│   ├── drift_metrics.py        # Wasserstein, KS, TV, JSD, transition matrices
│   ├── within_capture.py       # 30-min window noise floor + drift ratio
│   ├── statistics.py           # block bootstrap, Benjamini–Hochberg FDR
│   └── figures.py              # Figure 4–9 generation
├── config/
│   └── config.yaml             # All analyst-facing parameters in one place
├── results/                    # Derived per-tag CSVs (released with the paper)
│   ├── continuous_drift.csv
│   ├── discrete_drift.csv
│   ├── within_vs_between.csv
│   └── per_stage_summary.csv
├── figures/                    # PDF figures used in the paper
├── paper/
│   └── main.pdf                # The accompanying manuscript
├── docs/
│   ├── DATA_ACCESS.md          # How to obtain raw SWaT data from iTrust
│   └── REPRODUCIBILITY.md      # Step-by-step reproduction protocol
├── CITATION.cff                # Citation metadata (GitHub + Zenodo)
├── LICENSE                     # MIT for code; CC-BY-4.0 for derived data
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Citing

If you use this code or the derived tables in your own work, please cite
the paper:

```bibtex
@article{sayghe2026nonstationary,
  title   = {Non-Stationary Baselines in Industrial Control System Anomaly
             Detection: A Measurement Study of the {SWaT} Testbed},
  author  = {Sayghe, Ali and Almaysari, Abdulaziz J.},
  journal = {(Submitted)},
  year    = {2026}
}
```

The repository itself has its own DOI via Zenodo (see the *Cite this
repository* button on GitHub).

## Licence

- **Code** (`code/`, `config/`, build scripts): MIT — see [`LICENSE`](LICENSE).
- **Derived data** (`results/`): CC-BY-4.0. Attribution: cite the paper above.
- **Raw SWaT data**: not redistributed here. Obtain directly from iTrust
  (see [`docs/DATA_ACCESS.md`](docs/DATA_ACCESS.md)); their licence
  governs use.

## Contact

Ali Sayghe — Department of Electrical Engineering, Yanbu Industrial
College — `sayghea@rcjy.edu.sa` (corresponding author).
