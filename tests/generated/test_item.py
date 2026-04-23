"""Tests for the item transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.item import transform_item  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "item_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_item_dedupes_by_key():
    out = transform_item(_frame())
    assert len(out) == 2
    assert "item_id" in out.columns


def test_transform_item_adds_flag():
    out = transform_item(_frame())
    assert "is_high_amount" in out.columns
