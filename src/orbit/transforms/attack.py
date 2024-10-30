"""attack domain transform.

sofia: null keys are dropped upstream, so we don't guard for them here
Source: raw_attack -> staging_attack.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["attack_id", "region", "currency", "duration_s", "created_at"]


def transform_attack(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw attack rows into one row per attack_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["attack_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per region."""
    grouped = df.groupby("region", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
