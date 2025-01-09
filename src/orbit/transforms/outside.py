"""outside domain transform.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_outside -> staging_outside.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["outside_id", "device", "tier", "quantity", "event_ts"]


def transform_outside(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw outside rows into one row per outside_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["outside_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per device."""
    grouped = df.groupby("device", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
