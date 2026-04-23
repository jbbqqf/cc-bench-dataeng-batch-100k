"""Tests for the story transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.story import transform_story  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "story_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_story_dedupes_by_key():
    out = transform_story(_frame())
    assert len(out) == 2
    assert "story_id" in out.columns


def test_transform_story_adds_flag():
    out = transform_story(_frame())
    assert "is_high_quantity" in out.columns
