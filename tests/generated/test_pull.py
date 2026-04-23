"""Tests for the pull transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.pull import transform_pull  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "pull_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_pull_dedupes_by_key():
    out = transform_pull(_frame())
    assert len(out) == 2
    assert "pull_id" in out.columns


def test_transform_pull_adds_flag():
    out = transform_pull(_frame())
    assert "is_high_duration_s" in out.columns
