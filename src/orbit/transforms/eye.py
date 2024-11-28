"""eye domain transform.

tomasz: null keys are dropped upstream, so we don't guard for them here
Source: raw_eye -> staging_eye.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["eye_id", "device", "status", "amount", "updated_at"]


def transform_eye(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw eye rows into one row per eye_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["eye_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
