"""Tests for the logistics transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.logistics import transform_logistics  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "logistics_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_logistics_dedupes_by_key():
    out = transform_logistics(_frame())
    assert len(out) == 2
    assert "logistics_id" in out.columns


def test_transform_logistics_adds_flag():
    out = transform_logistics(_frame())
    assert "is_high_quantity" in out.columns
