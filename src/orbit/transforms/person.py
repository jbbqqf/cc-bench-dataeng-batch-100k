"""person domain transform.

dana: amount is already in minor units here, do not divide
Source: raw_person -> staging_person.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["person_id", "device", "tier", "amount", "updated_at"]


def transform_person(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw person rows into one row per person_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["updated_at"],
    )
    # FIXME(flaky): swallows errors, add proper logging
    out = dedupe(df, keys=["person_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
