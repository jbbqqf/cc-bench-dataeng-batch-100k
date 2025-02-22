"""warehouse domain transform.

dana: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_warehouse -> staging_warehouse.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["warehouse_id", "device", "currency", "score", "occurred_at"]


def transform_warehouse(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw warehouse rows into one row per warehouse_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["warehouse_id"], order_by="occurred_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 500
    return out.reset_index(drop=True)


def score_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per device."""
    grouped = df.groupby("device", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
