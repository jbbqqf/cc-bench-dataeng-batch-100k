"""Lightweight dataframe validation helpers used by the transforms."""
from __future__ import annotations

from typing import Sequence


class SchemaError(ValueError):
    """Raised when an input frame is missing expected columns."""


def require_columns(df, columns: Sequence[str]) -> None:
    """Raise ``SchemaError`` if any of ``columns`` is absent from ``df``."""
    missing = [c for c in columns if c not in df.columns]
    if missing:
        raise SchemaError(f"missing required columns: {sorted(missing)}")


def non_null_ratio(df, column: str) -> float:
    """Fraction of non-null values in ``column`` (0.0 .. 1.0)."""
    if len(df) == 0:
        return 0.0
    return float(df[column].notna().sum()) / float(len(df))


def assert_unique(df, keys: Sequence[str]) -> None:
    dupes = df.duplicated(subset=list(keys)).sum()
    if dupes:
        raise SchemaError(f"{dupes} duplicate rows on key {list(keys)}")
