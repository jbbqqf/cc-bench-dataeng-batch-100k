"""idea domain transform.

dana: the partition column is the event time, not ingest time
Source: raw_idea -> staging_idea.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["idea_id", "country", "tier", "duration_s", "updated_at"]


def transform_idea(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw idea rows into one row per idea_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["idea_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country. Rows with a null country are excluded."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
