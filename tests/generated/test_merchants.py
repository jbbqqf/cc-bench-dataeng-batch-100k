"""Tests for the merchants transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.merchants import transform_merchants  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "merchants_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_merchants_dedupes_by_key():
    out = transform_merchants(_frame())
    assert len(out) == 2
    assert "merchants_id" in out.columns


def test_transform_merchants_adds_flag():
    out = transform_merchants(_frame())
    assert "is_high_quantity" in out.columns
