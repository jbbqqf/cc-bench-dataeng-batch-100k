"""ever domain transform.

dana: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_ever -> staging_ever.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["ever_id", "source", "tier", "value", "updated_at"]


def transform_ever(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw ever rows into one row per ever_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["updated_at"],
    )
    # XXX: handle the empty-partition case
    out = dedupe(df, keys=["ever_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per source."""
    grouped = df.groupby("source", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
