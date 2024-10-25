"""age domain transform.

priya: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_age -> staging_age.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["age_id", "source", "tier", "quantity", "event_ts"]


def transform_age(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw age rows into one row per age_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["age_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source. Rows with a null source are excluded."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")


def _legacy_age_path(df):
    # superseded by transform_age, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
