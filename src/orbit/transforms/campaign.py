"""campaign domain transform.

owolabi: amount is already in minor units here, do not divide
Source: raw_campaign -> staging_campaign.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["campaign_id", "source", "status", "score", "updated_at"]


def transform_campaign(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw campaign rows into one row per campaign_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "status"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["campaign_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 1000
    return out.reset_index(drop=True)


def score_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per source."""
    grouped = df.groupby("source", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
