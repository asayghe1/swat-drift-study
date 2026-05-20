"""Figure generation.

See §5 of the paper. Generates Figures 4 (top), 5 (bottom), 6, 7, 8, 9
from the derived tables. Each function should write a single PDF to
`out_dir`.

If `--from-results` is set on the command line, the figure module can
be invoked standalone, reading the CSVs in `results/` and producing
the figures without re-running the full pipeline.
"""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

import pandas as pd


def fig_heatmap_top(table: dict[str, pd.DataFrame], out: Path, cfg: dict[str, Any]) -> None:
    """Figure 4: per-tag drift heatmap, upper half (~41 most-drifting tags)."""
    raise NotImplementedError("Replace with the author's heatmap implementation.")


def fig_heatmap_bottom(table: dict[str, pd.DataFrame], out: Path, cfg: dict[str, Any]) -> None:
    """Figure 5: per-tag drift heatmap, lower half (remaining tags + constant rows)."""
    raise NotImplementedError("Replace with the author's heatmap implementation.")


def fig_sensor_distributions(table: dict[str, pd.DataFrame], out: Path, cfg: dict[str, Any]) -> None:
    """Figure 6: marginal distributions of representative continuous tags."""
    raise NotImplementedError("Replace with the author's distribution plot.")


def fig_actuator_switching(table: dict[str, pd.DataFrame], out: Path, cfg: dict[str, Any]) -> None:
    """Figure 7: switching-rate and dwell-time comparison for top actuators."""
    raise NotImplementedError("Replace with the author's switching plot.")


def fig_transition_matrices(table: dict[str, pd.DataFrame], out: Path, cfg: dict[str, Any]) -> None:
    """Figure 8: row-normalised transition matrices for the most-changed state variable."""
    raise NotImplementedError("Replace with the author's transition-matrix plot.")


def fig_within_vs_between(table: dict[str, pd.DataFrame], out: Path, cfg: dict[str, Any]) -> None:
    """Figure 9: between-capture vs within-capture drift, log-log."""
    raise NotImplementedError("Replace with the author's scatter implementation.")


def generate_all(table: dict[str, pd.DataFrame], out_dir: Path, cfg: dict[str, Any]) -> None:
    """Generate every figure used in the paper."""
    out_dir.mkdir(parents=True, exist_ok=True)
    fig_heatmap_top(table, out_dir / "fig4a_drift_heatmap_top.pdf", cfg)
    fig_heatmap_bottom(table, out_dir / "fig4b_drift_heatmap_bottom.pdf", cfg)
    fig_sensor_distributions(table, out_dir / "fig6_sensor_distributions.pdf", cfg)
    fig_actuator_switching(table, out_dir / "fig7_actuator_switching.pdf", cfg)
    fig_transition_matrices(table, out_dir / "fig8_transition_matrices.pdf", cfg)
    fig_within_vs_between(table, out_dir / "fig9_within_vs_between.pdf", cfg)


def _from_results(results_dir: Path) -> dict[str, pd.DataFrame]:
    """Load the released CSV tables for standalone figure regeneration."""
    return {
        "continuous":      pd.read_csv(results_dir / "continuous_drift.csv"),
        "discrete":        pd.read_csv(results_dir / "discrete_drift.csv"),
        "within_between": pd.read_csv(results_dir / "within_vs_between.csv"),
        "per_stage":       pd.read_csv(results_dir / "per_stage_summary.csv"),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Figure regeneration from derived tables")
    ap.add_argument("--from-results", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--config", default="config/config.yaml")
    args = ap.parse_args()

    import yaml
    with open(args.config) as f:
        cfg = yaml.safe_load(f)

    table = _from_results(args.from_results)
    generate_all(table, args.out, cfg)


if __name__ == "__main__":
    main()
