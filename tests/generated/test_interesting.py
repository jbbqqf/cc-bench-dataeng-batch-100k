"""Tests for the interesting transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.interesting import transform_interesting  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "interesting_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_interesting_dedupes_by_key():
    out = transform_interesting(_frame())
    assert len(out) == 2
    assert "interesting_id" in out.columns


def test_transform_interesting_adds_flag():
    out = transform_interesting(_frame())
    assert "is_high_amount" in out.columns
