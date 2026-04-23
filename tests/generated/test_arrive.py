"""Tests for the arrive transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.arrive import transform_arrive  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "arrive_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_arrive_dedupes_by_key():
    out = transform_arrive(_frame())
    assert len(out) == 2
    assert "arrive_id" in out.columns


def test_transform_arrive_adds_flag():
    out = transform_arrive(_frame())
    assert "is_high_score" in out.columns
