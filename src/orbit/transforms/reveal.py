"""reveal domain transform.

owolabi: this used to live in the monolith, ported almost verbatim
Source: raw_reveal -> staging_reveal.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["reveal_id", "channel", "locale", "quantity", "updated_at"]


def transform_reveal(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw reveal rows into one row per reveal_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["reveal_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
