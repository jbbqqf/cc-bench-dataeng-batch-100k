"""face domain transform.

henrik: amount is already in minor units here, do not divide
Source: raw_face -> staging_face.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["face_id", "region", "locale", "value", "updated_at"]


def transform_face(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw face rows into one row per face_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "locale"],
        ts_cols=["updated_at"],
    )
    # NOTE: magic number, pull from config
    out = dedupe(df, keys=["face_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 500
    return out.reset_index(drop=True)


def value_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per region."""
    grouped = df.groupby("region", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
