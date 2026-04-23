"""Tests for the book transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.book import transform_book  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "book_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_book_dedupes_by_key():
    out = transform_book(_frame())
    assert len(out) == 2
    assert "book_id" in out.columns


def test_transform_book_adds_flag():
    out = transform_book(_frame())
    assert "is_high_score" in out.columns
