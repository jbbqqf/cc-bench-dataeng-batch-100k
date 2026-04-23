"""Tests for the pm transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.pm import transform_pm  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "pm_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_pm_dedupes_by_key():
    out = transform_pm(_frame())
    assert len(out) == 2
    assert "pm_id" in out.columns


def test_transform_pm_adds_flag():
    out = transform_pm(_frame())
    assert "is_high_duration_s" in out.columns
