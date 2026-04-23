"""Tests for the policy transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.policy import transform_policy  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "policy_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_policy_dedupes_by_key():
    out = transform_policy(_frame())
    assert len(out) == 2
    assert "policy_id" in out.columns


def test_transform_policy_adds_flag():
    out = transform_policy(_frame())
    assert "is_high_amount" in out.columns
