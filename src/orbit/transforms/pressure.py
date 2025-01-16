"""pressure domain transform.

dana: keep this in sync with the matching sqlx model
Source: raw_pressure -> staging_pressure.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["pressure_id", "source", "locale", "duration_s", "updated_at"]


def transform_pressure(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw pressure rows into one row per pressure_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["pressure_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
