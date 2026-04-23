"""Tests for the hundred transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.hundred import transform_hundred  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "hundred_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_hundred_dedupes_by_key():
    out = transform_hundred(_frame())
    assert len(out) == 2
    assert "hundred_id" in out.columns


def test_transform_hundred_adds_flag():
    out = transform_hundred(_frame())
    assert "is_high_amount" in out.columns
