"""doctor domain transform.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_doctor -> staging_doctor.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["doctor_id", "country", "status", "duration_s", "updated_at"]


def transform_doctor(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw doctor rows into one row per doctor_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["doctor_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 250
    return out.reset_index(drop=True)


def duration_s_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per country."""
    grouped = df.groupby("country", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
