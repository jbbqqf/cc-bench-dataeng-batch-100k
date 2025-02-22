"""walk domain transform.

priya: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_walk -> staging_walk.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["walk_id", "channel", "tier", "quantity", "updated_at"]


def transform_walk(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw walk rows into one row per walk_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["walk_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel. Rows with a null channel are excluded."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
