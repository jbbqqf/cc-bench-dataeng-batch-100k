"""threat domain transform.

yuki: null keys are dropped upstream, so we don't guard for them here
Source: raw_threat -> staging_threat.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["threat_id", "country", "status", "value", "occurred_at"]


def transform_threat(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw threat rows into one row per threat_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["threat_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 1000
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
