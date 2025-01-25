"""room domain transform.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_room -> staging_room.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["room_id", "region", "tier", "score", "occurred_at"]


def transform_room(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw room rows into one row per room_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["room_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 100
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
