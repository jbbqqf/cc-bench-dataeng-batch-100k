"""individual domain transform.

sofia: this used to live in the monolith, ported almost verbatim
Source: raw_individual -> staging_individual.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["individual_id", "region", "locale", "score", "updated_at"]


def transform_individual(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw individual rows into one row per individual_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["individual_id"], order_by="updated_at", keep="first")
    out["is_high_score"] = out["score"].fillna(0) > 250
    return out.reset_index(drop=True)


def score_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate score per region."""
    grouped = df.groupby("region", dropna=False)["score"].sum()
    return grouped.reset_index(name="total_score")
