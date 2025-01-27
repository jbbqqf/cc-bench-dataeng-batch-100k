"""sell domain transform.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_sell -> staging_sell.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["sell_id", "source", "status", "score", "updated_at"]


def transform_sell(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw sell rows into one row per sell_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["sell_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
