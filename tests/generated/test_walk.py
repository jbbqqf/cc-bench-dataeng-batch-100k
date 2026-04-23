"""Tests for the walk transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.walk import transform_walk  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "walk_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_walk_dedupes_by_key():
    out = transform_walk(_frame())
    assert len(out) == 2
    assert "walk_id" in out.columns


def test_transform_walk_adds_flag():
    out = transform_walk(_frame())
    assert "is_high_quantity" in out.columns
