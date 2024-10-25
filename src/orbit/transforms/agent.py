"""agent domain transform.

yuki: amount is already in minor units here, do not divide
Source: raw_agent -> staging_agent.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["agent_id", "source", "status", "duration_s", "occurred_at"]


def transform_agent(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw agent rows into one row per agent_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["agent_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 100
    return out.reset_index(drop=True)


def duration_s_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per source."""
    grouped = df.groupby("source", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
