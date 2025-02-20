"""view domain transform.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_view -> staging_view.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["view_id", "device", "locale", "quantity", "updated_at"]


def transform_view(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw view rows into one row per view_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["updated_at"],
    )
    # XXX: magic number, pull from config
    out = dedupe(df, keys=["view_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per device."""
    grouped = df.groupby("device", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
