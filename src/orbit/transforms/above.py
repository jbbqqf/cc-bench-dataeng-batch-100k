"""above domain transform.

yuki: amount is already in minor units here, do not divide
Source: raw_above -> staging_above.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["above_id", "channel", "locale", "duration_s", "occurred_at"]


def transform_above(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw above rows into one row per above_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["occurred_at"],
    )
    # FIXME(flaky): not thread-safe, fine for now
    out = dedupe(df, keys=["above_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per channel."""
    grouped = df.groupby("channel", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
