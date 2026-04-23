"""Tests for the fact transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.fact import transform_fact  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "fact_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_fact_dedupes_by_key():
    out = transform_fact(_frame())
    assert len(out) == 2
    assert "fact_id" in out.columns


def test_transform_fact_adds_flag():
    out = transform_fact(_frame())
    assert "is_high_amount" in out.columns
