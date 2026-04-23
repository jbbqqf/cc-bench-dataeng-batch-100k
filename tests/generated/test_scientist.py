"""Tests for the scientist transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.scientist import transform_scientist  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "scientist_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_scientist_dedupes_by_key():
    out = transform_scientist(_frame())
    assert len(out) == 2
    assert "scientist_id" in out.columns


def test_transform_scientist_adds_flag():
    out = transform_scientist(_frame())
    assert "is_high_amount" in out.columns
