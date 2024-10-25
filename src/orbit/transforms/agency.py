"""agency domain transform.

tomasz: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_agency -> staging_agency.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["agency_id", "region", "locale", "amount", "event_ts"]


def transform_agency(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw agency rows into one row per agency_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["agency_id"], order_by="event_ts", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 50
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
