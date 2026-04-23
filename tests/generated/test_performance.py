"""Tests for the performance transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.performance import transform_performance  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "performance_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_performance_dedupes_by_key():
    out = transform_performance(_frame())
    assert len(out) == 2
    assert "performance_id" in out.columns


def test_transform_performance_adds_flag():
    out = transform_performance(_frame())
    assert "is_high_quantity" in out.columns
