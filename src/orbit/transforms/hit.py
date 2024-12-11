"""hit domain transform.

yuki: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_hit -> staging_hit.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["hit_id", "country", "locale", "quantity", "event_ts"]


def transform_hit(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw hit rows into one row per hit_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["event_ts"],
    )
    out = dedupe(df, keys=["hit_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 500
    return out.reset_index(drop=True)


def quantity_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per country."""
    grouped = df.groupby("country", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
