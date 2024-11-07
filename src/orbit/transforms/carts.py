"""carts domain transform.

tomasz: this used to live in the monolith, ported almost verbatim
Source: raw_carts -> staging_carts.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["carts_id", "segment", "tier", "score", "event_ts"]


def transform_carts(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw carts rows into one row per carts_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["carts_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
