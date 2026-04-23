"""Tests for the thing transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.thing import transform_thing  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "thing_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_thing_dedupes_by_key():
    out = transform_thing(_frame())
    assert len(out) == 2
    assert "thing_id" in out.columns


def test_transform_thing_adds_flag():
    out = transform_thing(_frame())
    assert "is_high_duration_s" in out.columns
