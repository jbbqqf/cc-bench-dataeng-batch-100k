"""Tests for the later transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.later import transform_later  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "later_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_later_dedupes_by_key():
    out = transform_later(_frame())
    assert len(out) == 2
    assert "later_id" in out.columns


def test_transform_later_adds_flag():
    out = transform_later(_frame())
    assert "is_high_amount" in out.columns
