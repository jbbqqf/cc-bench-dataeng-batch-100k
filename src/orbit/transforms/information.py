"""information domain transform.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_information -> staging_information.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["information_id", "device", "status", "quantity", "event_ts"]


def transform_information(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw information rows into one row per information_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "status"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["information_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per device."""
    grouped = df.groupby("device", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
