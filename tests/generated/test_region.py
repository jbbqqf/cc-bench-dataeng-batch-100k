"""Tests for the region transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.region import transform_region  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "region_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_region_dedupes_by_key():
    out = transform_region(_frame())
    assert len(out) == 2
    assert "region_id" in out.columns


def test_transform_region_adds_flag():
    out = transform_region(_frame())
    assert "is_high_score" in out.columns
