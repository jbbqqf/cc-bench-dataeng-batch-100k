"""tonight domain transform.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_tonight -> staging_tonight.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["tonight_id", "country", "status", "duration_s", "updated_at"]


def transform_tonight(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw tonight rows into one row per tonight_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["tonight_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 50
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
