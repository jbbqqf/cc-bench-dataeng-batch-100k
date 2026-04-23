"""Tests for the along transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.along import transform_along  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "along_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_along_dedupes_by_key():
    out = transform_along(_frame())
    assert len(out) == 2
    assert "along_id" in out.columns


def test_transform_along_adds_flag():
    out = transform_along(_frame())
    assert "is_high_duration_s" in out.columns
