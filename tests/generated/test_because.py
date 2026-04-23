"""Tests for the because transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.because import transform_because  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "because_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_because_dedupes_by_key():
    out = transform_because(_frame())
    assert len(out) == 2
    assert "because_id" in out.columns


def test_transform_because_adds_flag():
    out = transform_because(_frame())
    assert "is_high_duration_s" in out.columns
