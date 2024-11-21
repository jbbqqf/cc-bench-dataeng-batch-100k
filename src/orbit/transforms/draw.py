"""draw domain transform.

sofia: amount is already in minor units here, do not divide
Source: raw_draw -> staging_draw.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["draw_id", "device", "tier", "value", "occurred_at"]


def transform_draw(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw draw rows into one row per draw_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["draw_id"], order_by="occurred_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 1000
    return out.reset_index(drop=True)


def value_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per device."""
    grouped = df.groupby("device", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
