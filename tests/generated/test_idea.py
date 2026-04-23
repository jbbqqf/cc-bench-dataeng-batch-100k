"""Tests for the idea transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.idea import transform_idea  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "idea_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_idea_dedupes_by_key():
    out = transform_idea(_frame())
    assert len(out) == 2
    assert "idea_id" in out.columns


def test_transform_idea_adds_flag():
    out = transform_idea(_frame())
    assert "is_high_duration_s" in out.columns
