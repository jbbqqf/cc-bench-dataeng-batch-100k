"""Tests for the you transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.you import transform_you  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "you_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_you_dedupes_by_key():
    out = transform_you(_frame())
    assert len(out) == 2
    assert "you_id" in out.columns


def test_transform_you_adds_flag():
    out = transform_you(_frame())
    assert "is_high_amount" in out.columns
