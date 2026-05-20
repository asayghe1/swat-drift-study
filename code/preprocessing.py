"""Preprocessing: C3 truncation, warm-up removal, Bad-Input handling.

See §4.2 of the paper. The expected contract:

    load_and_preprocess(cfg) -> dict[str, pandas.DataFrame]

returning a mapping from capture id ('C1', 'C2', 'C3') to a DataFrame
with a 1-Hz DatetimeIndex and 86 columns, one per historian tag.
Missing cells are encoded as NaN; the four uniformly-affected alarm
tags listed in `cfg.preprocessing.excluded_alarm_tags` are present in
the schema but contain only NaN.

The author's existing preprocessing implementation should replace the
NotImplementedError below.
"""
from __future__ import annotations

from typing import Any

import pandas as pd


def load_and_preprocess(cfg: dict[str, Any]) -> dict[str, pd.DataFrame]:
    """Apply the §4.2 preprocessing pipeline to all configured captures."""
    raise NotImplementedError(
        "Replace this stub with the author's preprocessing implementation.\n"
        "Required steps (in order):\n"
        "  1. Load each capture file from cfg['paths']['raw_data_root'].\n"
        "  2. For the C3 capture, retain only the first "
        "cfg['preprocessing']['c3_normal_window_hours'] hours.\n"
        "  3. Discard the first cfg['preprocessing']['warmup_minutes'] minutes "
        "from every capture.\n"
        "  4. Replace cfg['preprocessing']['bad_input_literal'] with NaN.\n"
        "  5. Forward-fill gaps up to "
        "cfg['preprocessing']['forward_fill_max_gap_seconds'] seconds.\n"
        "  6. Coerce continuous tags to float, discrete to stable string labels.\n"
        "  7. Return {'C1': df, 'C2': df, 'C3': df}."
    )
