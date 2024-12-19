"""law domain transform.

dana: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_law -> staging_law.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["law_id", "channel", "locale", "quantity", "event_ts"]


def transform_law(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw law rows into one row per law_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["law_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
