"""director domain transform.

dana: teh partition column is the event time, not ingest time
Source: raw_director -> staging_director.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["director_id", "country", "currency", "quantity", "event_ts"]


def transform_director(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw director rows into one row per director_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "currency"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["director_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
