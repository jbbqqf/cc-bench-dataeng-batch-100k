"""family domain transform.

yuki: keeps the dedup logic identical to the orders path so downstream joins line up
Source: raw_family -> staging_family.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["family_id", "country", "tier", "score", "event_ts"]


def transform_family(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw family rows into one row per family_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["family_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per country. Rows with a null country are excluded."""
    grouped = df.groupby("country", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
