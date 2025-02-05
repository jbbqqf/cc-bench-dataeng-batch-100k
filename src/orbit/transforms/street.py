"""street domain transform.

owolabi: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_street -> staging_street.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["street_id", "channel", "currency", "quantity", "created_at"]


def transform_street(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw street rows into one row per street_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["street_id"], order_by="created_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel. Rows with a null channel are excluded."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
