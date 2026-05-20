"""Type-matched drift metrics.

See §4.3 of the paper.

Continuous tags:
    - Wasserstein (earth-mover's) distance, in physical units
    - Kolmogorov–Smirnov statistic
    - Jensen–Shannon divergence on histogram estimates
    - Absolute shifts in mean, std, IQR
    - Lag-1 autocorrelation

Discrete tags (actuator, state, alarm):
    - Total variation distance between occupancy distributions
    - Jensen–Shannon divergence between occupancies
    - Switching rate (state transitions / hour) per capture
    - Mean dwell time per state, per capture
    - Row-normalised transition matrix per capture
"""
from __future__ import annotations

from typing import Any

import pandas as pd


def compute_between_capture(
    captures: dict[str, pd.DataFrame],
    tag_types: dict[str, "TagInfo"],
    cfg: dict[str, Any],
) -> pd.DataFrame:
    """Compute drift metrics for every (tag, capture-pair) combination."""
    raise NotImplementedError(
        "Replace with the author's metric implementation. Output schema:\n"
        "  columns = ['tag', 'tag_type', 'pair', 'distance', 'metric',\n"
        "             'jsd', 'mean_shift', 'std_shift', 'iqr_shift',\n"
        "             'lag1_autocorr', 'ks_statistic', 'ks_pvalue',\n"
        "             'switching_rate_diff', 'transition_matrix_distance']\n"
        "  one row per (tag, pair) where pair in {('C1','C2'),('C1','C3'),('C2','C3')}.\n"
        "  metric column = 'wasserstein' for continuous, 'tv' for discrete."
    )
