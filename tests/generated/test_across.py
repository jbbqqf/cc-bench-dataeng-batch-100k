"""Tests for the across transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.across import transform_across  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "across_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_across_dedupes_by_key():
    out = transform_across(_frame())
    assert len(out) == 2
    assert "across_id" in out.columns


def test_transform_across_adds_flag():
    out = transform_across(_frame())
    assert "is_high_amount" in out.columns
