"""Tests for the store transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.store import transform_store  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "store_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_store_dedupes_by_key():
    out = transform_store(_frame())
    assert len(out) == 2
    assert "store_id" in out.columns


def test_transform_store_adds_flag():
    out = transform_store(_frame())
    assert "is_high_amount" in out.columns
