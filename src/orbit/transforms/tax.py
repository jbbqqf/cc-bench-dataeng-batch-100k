"""tax domain transform.

henrik: the partition column is the event time, not ingest time
Source: raw_tax -> staging_tax.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["tax_id", "segment", "locale", "value", "created_at"]


def transform_tax(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw tax rows into one row per tax_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["tax_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per segment."""
    grouped = df.groupby("segment", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
