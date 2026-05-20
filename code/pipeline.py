"""Pipeline entry point.

Reads the configuration file, loads the three captures, runs the full
type-matched drift analysis, and writes the derived CSVs and figures.

Usage
-----
    python -m code.pipeline --config config/config.yaml

The implementation below is a SCAFFOLD. The author's existing analysis
code should be dropped into the module functions called from `main()`.
Each call site documents the inputs/outputs the rest of the pipeline
expects.
"""
from __future__ import annotations

import argparse
import logging
from pathlib import Path
from typing import Any

import yaml

from . import preprocessing, tag_classification, drift_metrics, within_capture, statistics, figures

log = logging.getLogger("pipeline")


def load_config(path: str | Path) -> dict[str, Any]:
    """Load the YAML config and return a plain dict."""
    with open(path) as f:
        return yaml.safe_load(f)


def main() -> None:
    ap = argparse.ArgumentParser(description="SWaT drift-study pipeline")
    ap.add_argument("--config", default="config/config.yaml")
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s  %(name)s  %(levelname)s  %(message)s",
    )

    cfg = load_config(args.config)
    out_root = Path(cfg["paths"]["out_root"])
    fig_root = Path(cfg["paths"]["figures_root"])
    out_root.mkdir(parents=True, exist_ok=True)
    fig_root.mkdir(parents=True, exist_ok=True)

    # 1. Load raw captures and apply preprocessing.
    log.info("Loading captures and preprocessing …")
    captures = preprocessing.load_and_preprocess(cfg)

    # 2. Classify each tag by name suffix and value cardinality.
    log.info("Classifying tags …")
    tag_types = tag_classification.classify(captures, cfg)

    # 3. Compute type-matched between-capture drift metrics.
    log.info("Computing between-capture drift …")
    between = drift_metrics.compute_between_capture(captures, tag_types, cfg)

    # 4. Estimate the within-capture noise floor for every tag.
    log.info("Computing within-capture noise floor …")
    within = within_capture.compute_noise_floor(captures, tag_types, cfg)

    # 5. Form the drift ratio and apply statistical treatment.
    log.info("Forming drift ratio and statistical scoring …")
    table = statistics.assemble(between, within, tag_types, cfg)

    # 6. Write derived CSV tables.
    log.info("Writing derived tables …")
    table["continuous"].to_csv(out_root / "continuous_drift.csv", index=False)
    table["discrete"].to_csv(out_root / "discrete_drift.csv", index=False)
    table["within_between"].to_csv(out_root / "within_vs_between.csv", index=False)
    table["per_stage"].to_csv(out_root / "per_stage_summary.csv", index=False)

    # 7. Generate figures.
    log.info("Generating figures …")
    figures.generate_all(table, out_dir=fig_root, cfg=cfg)

    log.info("Done. Derived tables → %s, figures → %s", out_root, fig_root)


if __name__ == "__main__":
    main()
