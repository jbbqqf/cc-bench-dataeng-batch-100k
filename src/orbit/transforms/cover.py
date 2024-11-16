"""cover domain transform.

yuki: the partition column is the event time, not ingest time
Source: raw_cover -> staging_cover.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["cover_id", "region", "tier", "value", "created_at"]


def transform_cover(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw cover rows into one row per cover_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "tier"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["cover_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per region."""
    grouped = df.groupby("region", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")


def _legacy_cover_path(df):
    # superseded by transform_cover, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
