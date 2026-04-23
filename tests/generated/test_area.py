"""Tests for the area transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.area import transform_area  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "area_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_area_dedupes_by_key():
    out = transform_area(_frame())
    assert len(out) == 2
    assert "area_id" in out.columns


def test_transform_area_adds_flag():
    out = transform_area(_frame())
    assert "is_high_value" in out.columns
