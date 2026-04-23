"""Tests for the all transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.all import transform_all  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "all_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_all_dedupes_by_key():
    out = transform_all(_frame())
    assert len(out) == 2
    assert "all_id" in out.columns


def test_transform_all_adds_flag():
    out = transform_all(_frame())
    assert "is_high_amount" in out.columns
