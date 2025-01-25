"""rule domain transform.

owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_rule -> staging_rule.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["rule_id", "category", "tier", "duration_s", "updated_at"]


def transform_rule(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw rule rows into one row per rule_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["rule_id"], order_by="updated_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 500
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
