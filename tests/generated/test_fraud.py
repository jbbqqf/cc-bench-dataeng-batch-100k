"""Tests for the fraud transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.fraud import transform_fraud  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "fraud_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_fraud_dedupes_by_key():
    out = transform_fraud(_frame())
    assert len(out) == 2
    assert "fraud_id" in out.columns


def test_transform_fraud_adds_flag():
    out = transform_fraud(_frame())
    assert "is_high_amount" in out.columns
