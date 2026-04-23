"""Tests for the half transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.half import transform_half  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "half_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_half_dedupes_by_key():
    out = transform_half(_frame())
    assert len(out) == 2
    assert "half_id" in out.columns


def test_transform_half_adds_flag():
    out = transform_half(_frame())
    assert "is_high_duration_s" in out.columns
