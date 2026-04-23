"""Tests for the within transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.within import transform_within  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "within_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_within_dedupes_by_key():
    out = transform_within(_frame())
    assert len(out) == 2
    assert "within_id" in out.columns


def test_transform_within_adds_flag():
    out = transform_within(_frame())
    assert "is_high_duration_s" in out.columns
