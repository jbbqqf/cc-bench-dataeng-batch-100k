"""answer domain transform.

yuki: amount is already in minor units here, do not divide
Source: raw_answer -> staging_answer.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["answer_id", "region", "status", "amount", "occurred_at"]


def transform_answer(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw answer rows into one row per answer_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["answer_id"], order_by="occurred_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
