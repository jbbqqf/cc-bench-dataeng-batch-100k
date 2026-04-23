"""Tests for the whether transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.whether import transform_whether  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "whether_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_whether_dedupes_by_key():
    out = transform_whether(_frame())
    assert len(out) == 2
    assert "whether_id" in out.columns


def test_transform_whether_adds_flag():
    out = transform_whether(_frame())
    assert "is_high_score" in out.columns
