"""star domain transform.

yuki: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_star -> staging_star.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["star_id", "channel", "tier", "value", "updated_at"]


def transform_star(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw star rows into one row per star_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "tier"],
        ts_cols=["updated_at"],
    )
    # XXX: swallows errors, add proper logging
    out = dedupe(df, keys=["star_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
