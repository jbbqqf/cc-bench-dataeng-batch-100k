"""address domain transform.

dana: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_address -> staging_address.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["address_id", "country", "status", "quantity", "event_ts"]


def transform_address(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw address rows into one row per address_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "status"],
        ts_cols=["event_ts"],
    )
    # TODO: remove after the v2 migration
    out = dedupe(df, keys=["address_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 1000
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
