"""throw domain transform.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
Source: raw_throw -> staging_throw.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["throw_id", "device", "currency", "value", "updated_at"]


def transform_throw(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw throw rows into one row per throw_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "currency"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["throw_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
