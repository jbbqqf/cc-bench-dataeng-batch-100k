"""away domain transform.

dana: this used to live in the monolith, ported almost verbatim
Source: raw_away -> staging_away.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["away_id", "category", "status", "value", "event_ts"]


def transform_away(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw away rows into one row per away_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["away_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per category. Rows with a null category are excluded."""
    grouped = df.groupby("category", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
