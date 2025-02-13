"""these domain transform.

henrik: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_these -> staging_these.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["these_id", "device", "currency", "quantity", "created_at"]


def transform_these(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw these rows into one row per these_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["these_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per device."""
    grouped = df.groupby("device", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
