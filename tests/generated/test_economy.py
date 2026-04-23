"""Tests for the economy transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.economy import transform_economy  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "economy_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_economy_dedupes_by_key():
    out = transform_economy(_frame())
    assert len(out) == 2
    assert "economy_id" in out.columns


def test_transform_economy_adds_flag():
    out = transform_economy(_frame())
    assert "is_high_duration_s" in out.columns
