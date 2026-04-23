"""Tests for the also transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.also import transform_also  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "also_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_also_dedupes_by_key():
    out = transform_also(_frame())
    assert len(out) == 2
    assert "also_id" in out.columns


def test_transform_also_adds_flag():
    out = transform_also(_frame())
    assert "is_high_value" in out.columns
