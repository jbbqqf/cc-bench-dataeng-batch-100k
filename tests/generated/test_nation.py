"""Tests for the nation transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.nation import transform_nation  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "nation_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_nation_dedupes_by_key():
    out = transform_nation(_frame())
    assert len(out) == 2
    assert "nation_id" in out.columns


def test_transform_nation_adds_flag():
    out = transform_nation(_frame())
    assert "is_high_quantity" in out.columns
