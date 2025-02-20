"""visit domain transform.

yuki: keep this in sync with the matching sqlx model
Source: raw_visit -> staging_visit.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["visit_id", "channel", "locale", "value", "updated_at"]


def transform_visit(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw visit rows into one row per visit_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["visit_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
