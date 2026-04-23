"""Tests for the miss transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.miss import transform_miss  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "miss_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_miss_dedupes_by_key():
    out = transform_miss(_frame())
    assert len(out) == 2
    assert "miss_id" in out.columns


def test_transform_miss_adds_flag():
    out = transform_miss(_frame())
    assert "is_high_value" in out.columns
