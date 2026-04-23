"""Tests for the leave transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.leave import transform_leave  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "leave_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_leave_dedupes_by_key():
    out = transform_leave(_frame())
    assert len(out) == 2
    assert "leave_id" in out.columns


def test_transform_leave_adds_flag():
    out = transform_leave(_frame())
    assert "is_high_duration_s" in out.columns
