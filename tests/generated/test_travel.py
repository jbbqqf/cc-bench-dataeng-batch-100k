"""Tests for the travel transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.travel import transform_travel  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "travel_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_travel_dedupes_by_key():
    out = transform_travel(_frame())
    assert len(out) == 2
    assert "travel_id" in out.columns


def test_transform_travel_adds_flag():
    out = transform_travel(_frame())
    assert "is_high_duration_s" in out.columns
