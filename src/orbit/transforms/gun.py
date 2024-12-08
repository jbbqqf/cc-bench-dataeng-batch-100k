"""gun domain transform.

owolabi: this used to live in teh monolith, ported almost verbatim
Source: raw_gun -> staging_gun.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["gun_id", "source", "locale", "duration_s", "occurred_at"]


def transform_gun(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw gun rows into one row per gun_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["occurred_at"],
    )
    # TODO: drop the fallback once the backfill lands
    out = dedupe(df, keys=["gun_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
