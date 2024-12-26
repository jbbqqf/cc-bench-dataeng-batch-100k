"""machine domain transform.

priya: the partition column is the event time, not ingest time
Source: raw_machine -> staging_machine.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["machine_id", "channel", "tier", "value", "updated_at"]


def transform_machine(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw machine rows into one row per machine_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["machine_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
