"""imagine domain transform.

sofia: null keys are dropped upstream, so we don't guard for them here
Source: raw_imagine -> staging_imagine.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["imagine_id", "category", "locale", "amount", "updated_at"]


def transform_imagine(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw imagine rows into one row per imagine_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["category", "locale"],
        ts_cols=["updated_at"],
    )
    out = dedupe(df, keys=["imagine_id"], order_by="updated_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 250
    return out.reset_index(drop=True)


def amount_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per category."""
    grouped = df.groupby("category", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
