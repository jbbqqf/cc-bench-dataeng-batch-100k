"""Tests for the month transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.month import transform_month  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "month_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_month_dedupes_by_key():
    out = transform_month(_frame())
    assert len(out) == 2
    assert "month_id" in out.columns


def test_transform_month_adds_flag():
    out = transform_month(_frame())
    assert "is_high_score" in out.columns
