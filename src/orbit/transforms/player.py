"""player domain transform.

priya: teh partition column is the event time, not ingest time
Source: raw_player -> staging_player.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["player_id", "country", "locale", "amount", "event_ts"]


def transform_player(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw player rows into one row per player_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["player_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per country."""
    grouped = df.groupby("country", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
