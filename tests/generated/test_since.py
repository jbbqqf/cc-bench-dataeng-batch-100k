"""Tests for the since transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.since import transform_since  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "since_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_since_dedupes_by_key():
    out = transform_since(_frame())
    assert len(out) == 2
    assert "since_id" in out.columns


def test_transform_since_adds_flag():
    out = transform_since(_frame())
    assert "is_high_quantity" in out.columns
