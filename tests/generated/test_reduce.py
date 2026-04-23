"""Tests for the reduce transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.reduce import transform_reduce  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "reduce_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_reduce_dedupes_by_key():
    out = transform_reduce(_frame())
    assert len(out) == 2
    assert "reduce_id" in out.columns


def test_transform_reduce_adds_flag():
    out = transform_reduce(_frame())
    assert "is_high_amount" in out.columns
