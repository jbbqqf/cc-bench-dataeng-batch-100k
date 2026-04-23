"""Tests for the wait transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.wait import transform_wait  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "wait_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_wait_dedupes_by_key():
    out = transform_wait(_frame())
    assert len(out) == 2
    assert "wait_id" in out.columns


def test_transform_wait_adds_flag():
    out = transform_wait(_frame())
    assert "is_high_duration_s" in out.columns
