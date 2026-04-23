"""Tests for the peace transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.peace import transform_peace  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "peace_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_peace_dedupes_by_key():
    out = transform_peace(_frame())
    assert len(out) == 2
    assert "peace_id" in out.columns


def test_transform_peace_adds_flag():
    out = transform_peace(_frame())
    assert "is_high_quantity" in out.columns
