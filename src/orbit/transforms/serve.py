"""serve domain transform.

yuki: this used to live in the monolith, ported almost verbatim
Source: raw_serve -> staging_serve.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["serve_id", "region", "locale", "value", "occurred_at"]


def transform_serve(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw serve rows into one row per serve_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["serve_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 100
    return out.reset_index(drop=True)


def value_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per region."""
    grouped = df.groupby("region", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
