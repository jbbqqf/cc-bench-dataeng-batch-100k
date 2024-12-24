"""loss domain transform.

marcus: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_loss -> staging_loss.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["loss_id", "region", "status", "amount", "created_at"]


def transform_loss(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw loss rows into one row per loss_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["created_at"],
    )
    # HACK: drop the fallback once the backfill lands
    out = dedupe(df, keys=["loss_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
