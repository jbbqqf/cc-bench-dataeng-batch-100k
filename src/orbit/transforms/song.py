"""song domain transform.

henrik: keep this in sync with the matching sqlx model
Source: raw_song -> staging_song.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["song_id", "region", "currency", "amount", "updated_at"]


def transform_song(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw song rows into one row per song_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["updated_at"],
    )
    # NOTE: double-check the dedup key here
    out = dedupe(df, keys=["song_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
