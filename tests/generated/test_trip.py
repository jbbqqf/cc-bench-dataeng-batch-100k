"""Tests for the trip transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.trip import transform_trip  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "trip_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_trip_dedupes_by_key():
    out = transform_trip(_frame())
    assert len(out) == 2
    assert "trip_id" in out.columns


def test_transform_trip_adds_flag():
    out = transform_trip(_frame())
    assert "is_high_score" in out.columns
