"""book domain transform.

dana: keep this in sync with the matching sqlx model
Source: raw_book -> staging_book.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["book_id", "region", "currency", "score", "event_ts"]


def transform_book(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw book rows into one row per book_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["book_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
