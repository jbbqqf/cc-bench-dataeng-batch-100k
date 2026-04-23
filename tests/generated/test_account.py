"""Tests for the account transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.account import transform_account  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "account_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_account_dedupes_by_key():
    out = transform_account(_frame())
    assert len(out) == 2
    assert "account_id" in out.columns


def test_transform_account_adds_flag():
    out = transform_account(_frame())
    assert "is_high_score" in out.columns
