"""Shared pandas transform plumbing.

Per-domain modules build on these so the cleaning rules stay consistent.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import pandas as pd

from ..utils.validation import require_columns


@dataclass
class TransformResult:
    frame: pd.DataFrame
    rows_in: int
    rows_out: int

    @property
    def dropped(self) -> int:
        return self.rows_in - self.rows_out


def clean_strings(df: pd.DataFrame, cols: Sequence[str]) -> pd.DataFrame:
    """Strip whitespace and normalise empty strings to NA on the given cols."""
    df = df.copy()
    for c in cols:
        if c in df.columns:
            df[c] = df[c].astype("string").str.strip()
            df[c] = df[c].replace("", pd.NA)
    return df


def coerce_timestamps(df: pd.DataFrame, cols: Sequence[str]) -> pd.DataFrame:
    df = df.copy()
    for c in cols:
        if c in df.columns:
            df[c] = pd.to_datetime(df[c], utc=True, errors="coerce")
    return df


def dedupe(
    df: pd.DataFrame,
    keys: Sequence[str],
    order_by: str | None = None,
    keep: str = "first",
) -> pd.DataFrame:
    """Drop duplicate rows on ``keys``.

    If ``order_by`` is given the frame is sorted ascending first, so ``keep``
    selects the earliest (``first``) or latest (``last``) record per key.
    """
    if order_by:
        df = df.sort_values(order_by)
    return df.drop_duplicates(subset=list(keys), keep=keep)


def base_transform(
    df: pd.DataFrame,
    *,
    required: Sequence[str],
    string_cols: Sequence[str] = (),
    ts_cols: Sequence[str] = (),
) -> pd.DataFrame:
    """The cleaning steps every domain runs before its bespoke logic."""
    require_columns(df, required)
    df = clean_strings(df, string_cols)
    df = coerce_timestamps(df, ts_cols)
    return df
