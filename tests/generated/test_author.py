"""Tests for the author transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.author import transform_author  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "author_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_author_dedupes_by_key():
    out = transform_author(_frame())
    assert len(out) == 2
    assert "author_id" in out.columns


def test_transform_author_adds_flag():
    out = transform_author(_frame())
    assert "is_high_amount" in out.columns
