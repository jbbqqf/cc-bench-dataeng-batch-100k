"""whom domain transform.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_whom -> staging_whom.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["whom_id", "country", "locale", "amount", "updated_at"]


def transform_whom(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw whom rows into one row per whom_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["updated_at"],
    )
    # TODO: swallows errors, add proper logging
    out = dedupe(df, keys=["whom_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
