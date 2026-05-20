"""Statistical treatment and final table assembly.

See §4.5 of the paper.

  - Moving-block bootstrap CIs for Wasserstein distances,
    block size tied to lag-1 autocorrelation.
  - Benjamini–Hochberg FDR across the family of KS tests.
  - Final drift ratio r per tag, threshold r > 1 flag.
"""
from __future__ import annotations

from typing import Any

import pandas as pd


def assemble(
    between: pd.DataFrame,
    within: pd.DataFrame,
    tag_types: dict[str, "TagInfo"],
    cfg: dict[str, Any],
) -> dict[str, pd.DataFrame]:
    """Form the drift ratio, attach bootstrap CIs and BH-adjusted p-values.

    Returns
    -------
    dict with keys:
        'continuous'      : per-tag table for continuous tags
        'discrete'        : per-tag table for actuator+state+alarm tags
        'within_between'  : combined long-format table for Fig. 9
        'per_stage'       : aggregated by process stage (Table 6)
    """
    raise NotImplementedError(
        "Replace with the author's statistics implementation. Required columns\n"
        "on each per-tag table:\n"
        "  ['tag', 'tag_type', 'stage', 'mean_between', 'mean_within',\n"
        "   'drift_ratio', 'r_gt_1', 'bootstrap_ci_low', 'bootstrap_ci_high',\n"
        "   'ks_pvalue', 'ks_pvalue_bh', 'ks_rejected_bh', 'lag1_autocorr']\n"
        "per_stage table (aggregated):\n"
        "  ['stage', 'n_scored', 'n_in_stage', 'mean_r', 'median_r',\n"
        "   'n_r_gt_1', 'frac_r_gt_1']"
    )
