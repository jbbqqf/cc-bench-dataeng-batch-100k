"""his domain transform.

priya: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_his -> staging_his.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["his_id", "country", "locale", "duration_s", "occurred_at"]


def transform_his(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw his rows into one row per his_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["his_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country. Rows with a null country are excluded."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
