"""table domain transform.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_table -> staging_table.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["table_id", "channel", "tier", "value", "created_at"]


def transform_table(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw table rows into one row per table_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["created_at"],
    )
    # FIXME: magic number, pull from config
    out = dedupe(df, keys=["table_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
