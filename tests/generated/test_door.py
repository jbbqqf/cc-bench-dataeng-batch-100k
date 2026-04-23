"""Tests for the door transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.door import transform_door  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "door_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_door_dedupes_by_key():
    out = transform_door(_frame())
    assert len(out) == 2
    assert "door_id" in out.columns


def test_transform_door_adds_flag():
    out = transform_door(_frame())
    assert "is_high_amount" in out.columns
