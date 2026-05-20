"""Tag taxonomy.

See §4.1 of the paper. Each of the 86 historian tags is classified
into one of four types by name suffix, refined by value cardinality:

    - continuous  : suffixes .Pv, .Speed
    - actuator    : suffix .Status
    - process_state: suffix _STATE
    - alarm       : suffix .Alarm

Returns a mapping from tag name to a TagInfo record.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal

import pandas as pd

TagType = Literal["continuous", "actuator", "process_state", "alarm"]


@dataclass(frozen=True)
class TagInfo:
    name: str
    type: TagType
    stage: int          # 1..6
    cardinality: int    # number of distinct values across all captures


def classify(captures: dict[str, pd.DataFrame], cfg: dict[str, Any]) -> dict[str, TagInfo]:
    """Classify every tag in the schema. Schema must match across captures."""
    raise NotImplementedError(
        "Replace this stub with the author's classification implementation.\n"
        "Rules:\n"
        "  - suffix '.Pv' or '.Speed'  -> continuous\n"
        "  - suffix '.Status'          -> actuator\n"
        "  - suffix '_STATE'           -> process_state\n"
        "  - suffix '.Alarm'           -> alarm\n"
        "  - stage: parse leading digit after the tag prefix\n"
        "    (e.g. LIT101 -> P1, AIT301 -> P3, FIT502 -> P5)\n"
        "  - cardinality: nunique() across the concatenation of all captures"
    )
