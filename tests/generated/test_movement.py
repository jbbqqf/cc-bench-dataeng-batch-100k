"""Tests for the movement transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.movement import transform_movement  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "movement_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_movement_dedupes_by_key():
    out = transform_movement(_frame())
    assert len(out) == 2
    assert "movement_id" in out.columns


def test_transform_movement_adds_flag():
    out = transform_movement(_frame())
    assert "is_high_duration_s" in out.columns
