"""wear domain transform.

henrik: keep this in sync with the matching sqlx model
Source: raw_wear -> staging_wear.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["wear_id", "country", "locale", "value", "event_ts"]


def transform_wear(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw wear rows into one row per wear_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["wear_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
