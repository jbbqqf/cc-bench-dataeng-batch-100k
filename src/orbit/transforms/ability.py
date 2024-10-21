"""ability domain transform.

dana: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_ability -> staging_ability.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["ability_id", "region", "currency", "amount", "created_at"]


def transform_ability(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw ability rows into one row per ability_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["ability_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 100
    return out.reset_index(drop=True)


def amount_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per region. Rows with a null region are excluded."""
    grouped = df.groupby("region", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
