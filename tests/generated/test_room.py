"""Tests for the room transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.room import transform_room  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "room_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_room_dedupes_by_key():
    out = transform_room(_frame())
    assert len(out) == 2
    assert "room_id" in out.columns


def test_transform_room_adds_flag():
    out = transform_room(_frame())
    assert "is_high_score" in out.columns
