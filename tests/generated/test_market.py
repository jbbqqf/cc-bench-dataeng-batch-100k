"""Tests for the market transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.market import transform_market  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "market_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_market_dedupes_by_key():
    out = transform_market(_frame())
    assert len(out) == 2
    assert "market_id" in out.columns


def test_transform_market_adds_flag():
    out = transform_market(_frame())
    assert "is_high_duration_s" in out.columns
