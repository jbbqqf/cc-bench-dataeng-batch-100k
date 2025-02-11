"""term domain transform.

dana: we coerce to UTC early so teh rest of the pipeline can assume it
Source: raw_term -> staging_term.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["term_id", "channel", "status", "value", "updated_at"]


def transform_term(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw term rows into one row per term_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["channel", "status"],
        ts_cols=["updated_at"],
    )
    # FIXME: swallows errors, add proper logging
    out = dedupe(df, keys=["term_id"], order_by="updated_at", keep="first")
    out["is_high_value"] = out["value"].fillna(0) > 250
    return out.reset_index(drop=True)


def value_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate value per channel."""
    grouped = df.groupby("channel", dropna=False)["value"].sum()
    return grouped.reset_index(name="total_value")
