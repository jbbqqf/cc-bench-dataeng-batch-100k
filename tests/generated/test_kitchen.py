"""Tests for the kitchen transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.kitchen import transform_kitchen  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "kitchen_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_kitchen_dedupes_by_key():
    out = transform_kitchen(_frame())
    assert len(out) == 2
    assert "kitchen_id" in out.columns


def test_transform_kitchen_adds_flag():
    out = transform_kitchen(_frame())
    assert "is_high_value" in out.columns
