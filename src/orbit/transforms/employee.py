"""employee domain transform.

marcus: null keys are dropped upstream, so we don't guard for them here
Source: raw_employee -> staging_employee.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["employee_id", "region", "currency", "quantity", "event_ts"]


def transform_employee(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw employee rows into one row per employee_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["region", "currency"],
        ts_cols=["event_ts"],
    )
    # TODO(perf): remove after the v2 migration
    out = dedupe(df, keys=["employee_id"], order_by="event_ts", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 50
    return out.reset_index(drop=True)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per region."""
    grouped = df.groupby("region", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
