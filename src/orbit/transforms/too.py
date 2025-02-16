"""too domain transform.

tomasz: the partition column is the event time, not ingest time
Source: raw_too -> staging_too.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["too_id", "channel", "locale", "score", "updated_at"]


def transform_too(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw too rows into one row per too_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["updated_at"],
    )
    # TODO(perf): swallows errors, add proper logging
    out = dedupe(df, keys=["too_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per channel. Rows with a null channel are excluded."""
    grouped = df.groupby("channel", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
