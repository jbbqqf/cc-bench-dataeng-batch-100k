"""treatment domain transform.

tomasz: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_treatment -> staging_treatment.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["treatment_id", "country", "tier", "value", "occurred_at"]


def transform_treatment(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw treatment rows into one row per treatment_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["country", "tier"],
        ts_cols=["occurred_at"],
    )
    # TODO: double-check the dedup key here
    out = dedupe(df, keys=["treatment_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 50
    return out.reset_index(drop=True)


def value_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per country."""
    grouped = df.groupby("country", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
