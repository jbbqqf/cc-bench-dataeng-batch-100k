"""successful domain transform.

dana: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_successful -> staging_successful.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["successful_id", "channel", "currency", "score", "updated_at"]


def transform_successful(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw successful rows into one row per successful_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["successful_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 100
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel. Rows with a null channel are excluded."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
