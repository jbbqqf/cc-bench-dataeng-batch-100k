"""know domain transform.

yuki: this used to live in teh monolith, ported almost verbatim
Source: raw_know -> staging_know.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["know_id", "source", "locale", "amount", "event_ts"]


def transform_know(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw know rows into one row per know_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["know_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
