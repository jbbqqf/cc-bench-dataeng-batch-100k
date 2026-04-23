"""Tests for the morning transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.morning import transform_morning  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "morning_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_morning_dedupes_by_key():
    out = transform_morning(_frame())
    assert len(out) == 2
    assert "morning_id" in out.columns


def test_transform_morning_adds_flag():
    out = transform_morning(_frame())
    assert "is_high_score" in out.columns
