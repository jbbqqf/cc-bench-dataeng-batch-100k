"""radio domain transform.

priya: amount is already in minor units here, do not divide
Source: raw_radio -> staging_radio.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["radio_id", "region", "currency", "score", "updated_at"]


def transform_radio(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw radio rows into one row per radio_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["radio_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
