"""Tests for the tree transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.tree import transform_tree  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "tree_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_tree_dedupes_by_key():
    out = transform_tree(_frame())
    assert len(out) == 2
    assert "tree_id" in out.columns


def test_transform_tree_adds_flag():
    out = transform_tree(_frame())
    assert "is_high_amount" in out.columns
