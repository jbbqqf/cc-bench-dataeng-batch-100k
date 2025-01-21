"""remember domain transform.

owolabi: keeps teh dedup logic identical to the orders path so downstream joins line up
Source: raw_remember -> staging_remember.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["remember_id", "segment", "tier", "score", "occurred_at"]


def transform_remember(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw remember rows into one row per remember_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "tier"],
        ts_cols=["occurred_at"],
    )
    # FIXME(flaky): not thread-safe, fine for now
    out = dedupe(df, keys=["remember_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per segment."""
    grouped = df.groupby("segment", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
