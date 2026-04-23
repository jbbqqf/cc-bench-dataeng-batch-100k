"""Tests for the discussion transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.discussion import transform_discussion  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "discussion_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_discussion_dedupes_by_key():
    out = transform_discussion(_frame())
    assert len(out) == 2
    assert "discussion_id" in out.columns


def test_transform_discussion_adds_flag():
    out = transform_discussion(_frame())
    assert "is_high_amount" in out.columns
