"""Tests for the pick transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.pick import transform_pick  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "pick_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_pick_dedupes_by_key():
    out = transform_pick(_frame())
    assert len(out) == 2
    assert "pick_id" in out.columns


def test_transform_pick_adds_flag():
    out = transform_pick(_frame())
    assert "is_high_score" in out.columns
