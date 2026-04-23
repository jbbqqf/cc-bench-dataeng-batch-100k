"""Tests for the usually transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.usually import transform_usually  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "usually_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_usually_dedupes_by_key():
    out = transform_usually(_frame())
    assert len(out) == 2
    assert "usually_id" in out.columns


def test_transform_usually_adds_flag():
    out = transform_usually(_frame())
    assert "is_high_duration_s" in out.columns
