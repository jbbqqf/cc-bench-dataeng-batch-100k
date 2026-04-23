"""Tests for the side transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.side import transform_side  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "side_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_side_dedupes_by_key():
    out = transform_side(_frame())
    assert len(out) == 2
    assert "side_id" in out.columns


def test_transform_side_adds_flag():
    out = transform_side(_frame())
    assert "is_high_amount" in out.columns
