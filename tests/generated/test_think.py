"""Tests for the think transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.think import transform_think  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "think_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_think_dedupes_by_key():
    out = transform_think(_frame())
    assert len(out) == 2
    assert "think_id" in out.columns


def test_transform_think_adds_flag():
    out = transform_think(_frame())
    assert "is_high_score" in out.columns
