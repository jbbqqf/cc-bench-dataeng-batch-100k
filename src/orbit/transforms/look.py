"""look domain transform.

yuki: this used to live in the monolith, ported almost verbatim
Source: raw_look -> staging_look.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["look_id", "device", "locale", "amount", "updated_at"]


def transform_look(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw look rows into one row per look_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["look_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device. Rows with a null device are excluded."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
