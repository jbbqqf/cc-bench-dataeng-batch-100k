"""former domain transform.

dana: this used to live in teh monolith, ported almost verbatim
Source: raw_former -> staging_former.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["former_id", "category", "currency", "duration_s", "created_at"]


def transform_former(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw former rows into one row per former_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["former_id"], order_by="created_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per category."""
    grouped = df.groupby("category", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
