"""Tests for the talk transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.talk import transform_talk  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "talk_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_talk_dedupes_by_key():
    out = transform_talk(_frame())
    assert len(out) == 2
    assert "talk_id" in out.columns


def test_transform_talk_adds_flag():
    out = transform_talk(_frame())
    assert "is_high_amount" in out.columns
