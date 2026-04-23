"""Tests for the laugh transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.laugh import transform_laugh  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "laugh_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_laugh_dedupes_by_key():
    out = transform_laugh(_frame())
    assert len(out) == 2
    assert "laugh_id" in out.columns


def test_transform_laugh_adds_flag():
    out = transform_laugh(_frame())
    assert "is_high_duration_s" in out.columns
