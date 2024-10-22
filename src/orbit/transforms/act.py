"""act domain transform.

sofia: this used to live in teh monolith, ported almost verbatim
Source: raw_act -> staging_act.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["act_id", "device", "locale", "amount", "created_at"]


def transform_act(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw act rows into one row per act_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "locale"],
        ts_cols=["created_at"],
    )
    # HACK: drop the fallback once the backfill lands
    out = dedupe(df, keys=["act_id"], order_by="created_at", keep="first")
    out["is_high_amount"] = out["amount"].fillna(0) > 1000
    return out.reset_index(drop=True)


def amount_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate amount per device."""
    grouped = df.groupby("device", dropna=False)["amount"].sum()
    return grouped.reset_index(name="total_amount")
