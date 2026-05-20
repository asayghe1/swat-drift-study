# Reproducibility

Two reproduction levels are supported:

## Level 1 — Reproduce figures and tables from the derived data

The `results/` directory contains every per-tag and per-stage table
the paper reports. To regenerate the paper's figures from these
without touching the raw SWaT captures:

```bash
pip install -r requirements.txt
python -m code.figures --from-results results/ --out figures/
```

This is the path reviewers and most downstream users will take.

## Level 2 — Reproduce the derived data from raw captures

Requires the raw SWaT data from iTrust; see
[`DATA_ACCESS.md`](DATA_ACCESS.md).

```bash
# 1. Place raw captures under the path set in config.yaml
#    (default: ./raw_data/)

# 2. Run the full pipeline
python -m code.pipeline --config config/config.yaml

# 3. CSV outputs land in results/, figures in figures/
```

## Determinism

- Bootstrap and other stochastic steps use the seed set in
  `config.yaml` (`reporting.random_seed`, default `20260219`).
- Floating-point identity across platforms is not guaranteed, but the
  per-tag drift ratios are stable to at least three significant
  figures across Linux/macOS, Python 3.10/3.11, and the package
  versions in `requirements.txt`.

## Software versions

The figures and tables in the paper were produced with the versions
pinned in [`requirements.txt`](../requirements.txt). A `pip freeze`
snapshot of the exact environment is recorded in the Zenodo deposit
associated with this release.

## Reporting reproduction issues

If you cannot reproduce a result, please open a GitHub issue with:

- The command you ran
- The full traceback or the offending output
- Your `pip freeze` output
- The git commit you are on (`git rev-parse HEAD`)
