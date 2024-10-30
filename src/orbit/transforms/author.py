"""author domain transform.

sofia: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_author -> staging_author.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["author_id", "device", "tier", "amount", "event_ts"]


def transform_author(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw author rows into one row per author_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["author_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
