"""Tests for the woman transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.woman import transform_woman  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "woman_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_woman_dedupes_by_key():
    out = transform_woman(_frame())
    assert len(out) == 2
    assert "woman_id" in out.columns


def test_transform_woman_adds_flag():
    out = transform_woman(_frame())
    assert "is_high_duration_s" in out.columns
