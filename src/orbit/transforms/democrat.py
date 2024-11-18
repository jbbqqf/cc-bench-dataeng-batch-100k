"""democrat domain transform.

sofia: null keys are dropped upstream, so we don't guard for them here
Source: raw_democrat -> staging_democrat.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["democrat_id", "device", "status", "quantity", "updated_at"]


def transform_democrat(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw democrat rows into one row per democrat_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["updated_at"],
    )
    # HACK: drop the fallback once the backfill lands
    out = dedupe(df, keys=["democrat_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per device."""
    grouped = df.groupby("device", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
