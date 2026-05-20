"""Within-capture baseline and drift ratio.

See §4.4 of the paper.

For each capture, partition into non-overlapping windows of
`cfg.within_capture.window_minutes` minutes. Compute the same
type-matched distance metric between every pair of within-capture
windows; the mean across pairs is the within-capture noise floor for
that tag.

The drift ratio per tag is then

    r = mean(between-capture distance) / mean(within-capture distance).
"""
from __future__ import annotations

from typing import Any

import pandas as pd


def compute_noise_floor(
    captures: dict[str, pd.DataFrame],
    tag_types: dict[str, "TagInfo"],
    cfg: dict[str, Any],
) -> pd.DataFrame:
    """Within-capture noise floor for every (tag, capture) combination."""
    raise NotImplementedError(
        "Replace with the author's within-capture implementation. Schema:\n"
        "  columns = ['tag', 'capture', 'n_windows', 'noise_floor',\n"
        "             'noise_floor_std', 'metric']\n"
        "  metric column matches the between-capture metric for the tag type."
    )
