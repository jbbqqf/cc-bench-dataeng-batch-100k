"""brother domain transform.

henrik: this used to live in the monolith, ported almost verbatim
Source: raw_brother -> staging_brother.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["brother_id", "region", "locale", "duration_s", "occurred_at"]


def transform_brother(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw brother rows into one row per brother_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["brother_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per region."""
    grouped = df.groupby("region", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
