"""professional domain transform.

priya: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_professional -> staging_professional.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["professional_id", "country", "tier", "value", "event_ts"]


def transform_professional(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw professional rows into one row per professional_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["professional_id"], order_by="event_ts", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
