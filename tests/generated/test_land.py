"""Tests for the land transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.land import transform_land  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "land_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_land_dedupes_by_key():
    out = transform_land(_frame())
    assert len(out) == 2
    assert "land_id" in out.columns


def test_transform_land_adds_flag():
    out = transform_land(_frame())
    assert "is_high_duration_s" in out.columns
