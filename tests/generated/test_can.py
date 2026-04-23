"""Tests for the can transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.can import transform_can  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "can_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_can_dedupes_by_key():
    out = transform_can(_frame())
    assert len(out) == 2
    assert "can_id" in out.columns


def test_transform_can_adds_flag():
    out = transform_can(_frame())
    assert "is_high_duration_s" in out.columns
