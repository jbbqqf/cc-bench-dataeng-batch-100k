"""Tests for the above transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.above import transform_above  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "above_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_above_dedupes_by_key():
    out = transform_above(_frame())
    assert len(out) == 2
    assert "above_id" in out.columns


def test_transform_above_adds_flag():
    out = transform_above(_frame())
    assert "is_high_duration_s" in out.columns
