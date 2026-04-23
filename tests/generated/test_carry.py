"""Tests for the carry transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.carry import transform_carry  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "carry_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_carry_dedupes_by_key():
    out = transform_carry(_frame())
    assert len(out) == 2
    assert "carry_id" in out.columns


def test_transform_carry_adds_flag():
    out = transform_carry(_frame())
    assert "is_high_amount" in out.columns
