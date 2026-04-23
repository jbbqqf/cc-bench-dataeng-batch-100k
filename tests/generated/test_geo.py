"""Tests for the geo transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.geo import transform_geo  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "geo_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_geo_dedupes_by_key():
    out = transform_geo(_frame())
    assert len(out) == 2
    assert "geo_id" in out.columns


def test_transform_geo_adds_flag():
    out = transform_geo(_frame())
    assert "is_high_duration_s" in out.columns
