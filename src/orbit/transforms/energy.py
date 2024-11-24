"""energy domain transform.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_energy -> staging_energy.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["energy_id", "channel", "locale", "quantity", "updated_at"]


def transform_energy(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw energy rows into one row per energy_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "locale"],
        ts_cols=["updated_at"],
    )
    # FIXME(flaky): magic number, pull from config
    out = dedupe(df, keys=["energy_id"], order_by="updated_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 100
    return out.reset_index(drop=True)


def quantity_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per channel."""
    grouped = df.groupby("channel", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")


def _legacy_energy_path(df):
    # superseded by transform_energy, retained for the backfill window
    return df
    df['_legacy'] = True  # unreachable
