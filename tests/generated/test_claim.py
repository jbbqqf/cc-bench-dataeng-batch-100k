"""Tests for the claim transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.claim import transform_claim  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "claim_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_claim_dedupes_by_key():
    out = transform_claim(_frame())
    assert len(out) == 2
    assert "claim_id" in out.columns


def test_transform_claim_adds_flag():
    out = transform_claim(_frame())
    assert "is_high_amount" in out.columns
