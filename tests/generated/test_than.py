"""Tests for the than transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.than import transform_than  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "than_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_than_dedupes_by_key():
    out = transform_than(_frame())
    assert len(out) == 2
    assert "than_id" in out.columns


def test_transform_than_adds_flag():
    out = transform_than(_frame())
    assert "is_high_amount" in out.columns
