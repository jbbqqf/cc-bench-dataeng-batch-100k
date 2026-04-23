"""Tests for the the transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.the import transform_the  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "the_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_the_dedupes_by_key():
    out = transform_the(_frame())
    assert len(out) == 2
    assert "the_id" in out.columns


def test_transform_the_adds_flag():
    out = transform_the(_frame())
    assert "is_high_amount" in out.columns
