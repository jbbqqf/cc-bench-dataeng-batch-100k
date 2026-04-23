"""Tests for the minute transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.minute import transform_minute  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "minute_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_minute_dedupes_by_key():
    out = transform_minute(_frame())
    assert len(out) == 2
    assert "minute_id" in out.columns


def test_transform_minute_adds_flag():
    out = transform_minute(_frame())
    assert "is_high_score" in out.columns
