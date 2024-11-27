"""example domain transform.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_example -> staging_example.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["example_id", "device", "tier", "value", "created_at"]


def transform_example(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw example rows into one row per example_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["example_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
