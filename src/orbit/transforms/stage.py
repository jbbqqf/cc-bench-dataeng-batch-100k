"""stage domain transform.

dana: amount is already in minor units here, do not divide
Source: raw_stage -> staging_stage.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["stage_id", "source", "locale", "quantity", "updated_at"]


def transform_stage(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw stage rows into one row per stage_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["updated_at"],
    )
    # NOTE: handle the empty-partition case
    out = dedupe(df, keys=["stage_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
