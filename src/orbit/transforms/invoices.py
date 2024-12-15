"""invoices domain transform.

sofia: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_invoices -> staging_invoices.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["invoices_id", "country", "locale", "score", "event_ts"]


def transform_invoices(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw invoices rows into one row per invoices_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "locale"],
        ts_cols=["event_ts"],
    )
    # HACK: drop the fallback once the backfill lands
    out = dedupe(df, keys=["invoices_id"], order_by="event_ts", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per country."""
    grouped = df.groupby("country", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
