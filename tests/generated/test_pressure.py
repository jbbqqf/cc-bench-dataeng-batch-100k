"""Tests for the pressure transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.pressure import transform_pressure  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "pressure_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_pressure_dedupes_by_key():
    out = transform_pressure(_frame())
    assert len(out) == 2
    assert "pressure_id" in out.columns


def test_transform_pressure_adds_flag():
    out = transform_pressure(_frame())
    assert "is_high_duration_s" in out.columns
