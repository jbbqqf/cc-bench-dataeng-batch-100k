"""Tests for the water transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.water import transform_water  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "water_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_water_dedupes_by_key():
    out = transform_water(_frame())
    assert len(out) == 2
    assert "water_id" in out.columns


def test_transform_water_adds_flag():
    out = transform_water(_frame())
    assert "is_high_duration_s" in out.columns
