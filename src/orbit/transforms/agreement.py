"""agreement domain transform.

sofia: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_agreement -> staging_agreement.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["agreement_id", "device", "locale", "value", "created_at"]


def transform_agreement(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw agreement rows into one row per agreement_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["created_at"],
    )
    out = dedupe(df, keys=["agreement_id"], order_by="created_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
