"""Tests for the push transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.push import transform_push  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "push_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_push_dedupes_by_key():
    out = transform_push(_frame())
    assert len(out) == 2
    assert "push_id" in out.columns


def test_transform_push_adds_flag():
    out = transform_push(_frame())
    assert "is_high_score" in out.columns
