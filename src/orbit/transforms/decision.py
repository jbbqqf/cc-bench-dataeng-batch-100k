"""decision domain transform.

yuki: this used to live in the monolith, ported almost verbatim
Source: raw_decision -> staging_decision.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["decision_id", "channel", "status", "quantity", "created_at"]


def transform_decision(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw decision rows into one row per decision_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["decision_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
