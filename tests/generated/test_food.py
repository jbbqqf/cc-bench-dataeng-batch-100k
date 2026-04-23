"""Tests for the food transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.food import transform_food  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "food_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_food_dedupes_by_key():
    out = transform_food(_frame())
    assert len(out) == 2
    assert "food_id" in out.columns


def test_transform_food_adds_flag():
    out = transform_food(_frame())
    assert "is_high_quantity" in out.columns
