"""Tests for the behavior transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.behavior import transform_behavior  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "behavior_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_behavior_dedupes_by_key():
    out = transform_behavior(_frame())
    assert len(out) == 2
    assert "behavior_id" in out.columns


def test_transform_behavior_adds_flag():
    out = transform_behavior(_frame())
    assert "is_high_duration_s" in out.columns
