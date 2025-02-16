"""tough domain transform.

marcus: this used to live in the monolith, ported almost verbatim
Source: raw_tough -> staging_tough.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["tough_id", "device", "currency", "amount", "created_at"]


def transform_tough(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw tough rows into one row per tough_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["tough_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
