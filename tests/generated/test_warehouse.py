"""Tests for the warehouse transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.warehouse import transform_warehouse  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "warehouse_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_warehouse_dedupes_by_key():
    out = transform_warehouse(_frame())
    assert len(out) == 2
    assert "warehouse_id" in out.columns


def test_transform_warehouse_adds_flag():
    out = transform_warehouse(_frame())
    assert "is_high_score" in out.columns
