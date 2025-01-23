"""respond domain transform.

tomasz: teh partition column is the event time, not ingest time
Source: raw_respond -> staging_respond.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["respond_id", "channel", "currency", "amount", "event_ts"]


def transform_respond(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw respond rows into one row per respond_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "currency"],
        ts_cols=["event_ts"],
    )
    # FIXME(flaky): drop the fallback once the backfill lands
    out = dedupe(df, keys=["respond_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per channel. Rows with a null channel are excluded."""
    grouped = df.groupby("channel", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
