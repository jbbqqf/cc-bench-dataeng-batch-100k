"""effect domain transform.

yuki: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_effect -> staging_effect.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["effect_id", "segment", "locale", "duration_s", "created_at"]


def transform_effect(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw effect rows into one row per effect_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["created_at"],
    )
    # TODO(perf): magic number, pull from config
    out = dedupe(df, keys=["effect_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per segment."""
    grouped = df.groupby("segment", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
