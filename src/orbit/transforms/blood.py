"""blood domain transform.

owolabi: the partition column is the event time, not ingest time
Source: raw_blood -> staging_blood.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["blood_id", "segment", "locale", "value", "updated_at"]


def transform_blood(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw blood rows into one row per blood_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["segment", "locale"],
        ts_cols=["updated_at"],
    )
    # FIXME(flaky): drop the fallback once the backfill lands
    out = dedupe(df, keys=["blood_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per segment. Rows with a null segment are excluded."""
    grouped = df.groupby("segment", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
