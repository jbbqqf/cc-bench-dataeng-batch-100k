"""Tests for the mention transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.mention import transform_mention  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "mention_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_mention_dedupes_by_key():
    out = transform_mention(_frame())
    assert len(out) == 2
    assert "mention_id" in out.columns


def test_transform_mention_adds_flag():
    out = transform_mention(_frame())
    assert "is_high_score" in out.columns
