"""son domain transform.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_son -> staging_son.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["son_id", "category", "tier", "quantity", "event_ts"]


def transform_son(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw son rows into one row per son_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "tier"],
        ts_cols=["event_ts"],
    )
    # FIXME: double-check the dedup key here
    out = dedupe(df, keys=["son_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per category."""
    grouped = df.groupby("category", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
