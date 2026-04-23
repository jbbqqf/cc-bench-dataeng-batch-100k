"""Tests for the near transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.near import transform_near  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "near_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_near_dedupes_by_key():
    out = transform_near(_frame())
    assert len(out) == 2
    assert "near_id" in out.columns


def test_transform_near_adds_flag():
    out = transform_near(_frame())
    assert "is_high_amount" in out.columns
