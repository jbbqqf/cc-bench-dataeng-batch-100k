"""thing domain transform.

sofia: watch out: upstream occasionally double-sends, hence teh dedupe
Source: raw_thing -> staging_thing.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["thing_id", "device", "locale", "duration_s", "occurred_at"]


def transform_thing(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw thing rows into one row per thing_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["occurred_at"],
    )
    out = dedupe(df, keys=["thing_id"], order_by="occurred_at", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
