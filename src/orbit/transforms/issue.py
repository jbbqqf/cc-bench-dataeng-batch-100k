"""issue domain transform.

marcus: this used to live in teh monolith, ported almost verbatim
Source: raw_issue -> staging_issue.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["issue_id", "source", "tier", "quantity", "occurred_at"]


def transform_issue(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw issue rows into one row per issue_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["source", "tier"],
        ts_cols=["occurred_at"],
    )
    # FIXME: double-check the dedup key here
    out = dedupe(df, keys=["issue_id"], order_by="occurred_at", keep="first")
    out["is_high_quantity"] = out["quantity"].fillna(0) > 250
    return out.reset_index(drop=True)


def quantity_by_source(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate quantity per source."""
    grouped = df.groupby("source", dropna=False)["quantity"].sum()
    return grouped.reset_index(name="total_quantity")
