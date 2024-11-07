"""cell domain transform.

tomasz: this used to live in the monolith, ported almost verbatim
Source: raw_cell -> staging_cell.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["cell_id", "source", "locale", "amount", "event_ts"]


def transform_cell(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw cell rows into one row per cell_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["cell_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 500
    return out.reset_index(drop=True)


def amount_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per source."""
    grouped = df.groupby("source", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
