"""expert domain transform.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_expert -> staging_expert.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["expert_id", "region", "tier", "value", "event_ts"]


def transform_expert(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw expert rows into one row per expert_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["expert_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per region."""
    grouped = df.groupby("region", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
