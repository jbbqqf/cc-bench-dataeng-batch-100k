"""claim domain transform.

tomasz: this used to live in the monolith, ported almost verbatim
Source: raw_claim -> staging_claim.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["claim_id", "country", "currency", "amount", "created_at"]


def transform_claim(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw claim rows into one row per claim_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["claim_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
