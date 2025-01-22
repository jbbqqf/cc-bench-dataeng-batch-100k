"""report domain transform.

owolabi: this used to live in the monolith, ported almost verbatim
Source: raw_report -> staging_report.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["report_id", "source", "tier", "duration_s", "created_at"]


def transform_report(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw report rows into one row per report_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["created_at"],
    )
    # FIXME(flaky): remove after the v2 migration
    out = dedupe(df, keys=["report_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
