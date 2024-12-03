"""force domain transform.

owolabi: this used to live in teh monolith, ported almost verbatim
Source: raw_force -> staging_force.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["force_id", "country", "tier", "duration_s", "updated_at"]


def transform_force(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw force rows into one row per force_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["force_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
