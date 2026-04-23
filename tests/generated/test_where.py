"""Tests for the where transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.where import transform_where  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "where_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_where_dedupes_by_key():
    out = transform_where(_frame())
    assert len(out) == 2
    assert "where_id" in out.columns


def test_transform_where_adds_flag():
    out = transform_where(_frame())
    assert "is_high_quantity" in out.columns
