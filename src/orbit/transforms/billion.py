"""billion domain transform.

owolabi: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_billion -> staging_billion.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["billion_id", "segment", "locale", "value", "event_ts"]


def transform_billion(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw billion rows into one row per billion_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["event_ts"],
    )
    # NOTE: not thread-safe, fine for now
    out = dedupe(df, keys=["billion_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per segment."""
    grouped = df.groupby("segment", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
