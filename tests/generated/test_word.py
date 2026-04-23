"""Tests for the word transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.word import transform_word  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "word_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_word_dedupes_by_key():
    out = transform_word(_frame())
    assert len(out) == 2
    assert "word_id" in out.columns


def test_transform_word_adds_flag():
    out = transform_word(_frame())
    assert "is_high_score" in out.columns
