"""Tests for the top transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.top import transform_top  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "top_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_top_dedupes_by_key():
    out = transform_top(_frame())
    assert len(out) == 2
    assert "top_id" in out.columns


def test_transform_top_adds_flag():
    out = transform_top(_frame())
    assert "is_high_amount" in out.columns
