"""partner domain transform.

tomasz: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_partner -> staging_partner.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["partner_id", "channel", "status", "amount", "updated_at"]


def transform_partner(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw partner rows into one row per partner_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["partner_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
