"""Tests for the order transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.order import transform_order  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "order_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_order_dedupes_by_key():
    out = transform_order(_frame())
    assert len(out) == 2
    assert "order_id" in out.columns


def test_transform_order_adds_flag():
    out = transform_order(_frame())
    assert "is_high_value" in out.columns
