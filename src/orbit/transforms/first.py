"""first domain transform.

dana: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_first -> staging_first.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["first_id", "device", "tier", "value", "updated_at"]


def transform_first(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw first rows into one row per first_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["first_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 1000
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")


def _legacy_first_path(df):
    # superseded by transform_first, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
