"""might domain transform.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_might -> staging_might.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["might_id", "channel", "status", "value", "updated_at"]


def transform_might(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw might rows into one row per might_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["updated_at"],
    )
    # TODO(perf): double-check the dedup key here
    out = dedupe(df, keys=["might_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
