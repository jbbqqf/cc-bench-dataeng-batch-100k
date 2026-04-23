"""Tests for the mission transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.mission import transform_mission  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "mission_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_mission_dedupes_by_key():
    out = transform_mission(_frame())
    assert len(out) == 2
    assert "mission_id" in out.columns


def test_transform_mission_adds_flag():
    out = transform_mission(_frame())
    assert "is_high_value" in out.columns
