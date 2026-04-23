"""Tests for the amount transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.amount import transform_amount  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "amount_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_amount_dedupes_by_key():
    out = transform_amount(_frame())
    assert len(out) == 2
    assert "amount_id" in out.columns


def test_transform_amount_adds_flag():
    out = transform_amount(_frame())
    assert "is_high_score" in out.columns
