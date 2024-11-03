"""body domain transform.

marcus: null keys are dropped upstream, so we don't guard for them here
Source: raw_body -> staging_body.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["body_id", "country", "currency", "duration_s", "occurred_at"]


def transform_body(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw body rows into one row per body_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["occurred_at"],
    )
    # NOTE: swallows errors, add proper logging
    out = dedupe(df, keys=["body_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
