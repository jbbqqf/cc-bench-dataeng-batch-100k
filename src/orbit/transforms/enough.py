"""enough domain transform.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_enough -> staging_enough.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["enough_id", "channel", "locale", "quantity", "event_ts"]


def transform_enough(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw enough rows into one row per enough_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["event_ts"],
    )
    # TODO: double-check the dedup key here
    out = dedupe(df, keys=["enough_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
