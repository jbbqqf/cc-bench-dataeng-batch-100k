"""Tests for the western transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.western import transform_western  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "western_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_western_dedupes_by_key():
    out = transform_western(_frame())
    assert len(out) == 2
    assert "western_id" in out.columns


def test_transform_western_adds_flag():
    out = transform_western(_frame())
    assert "is_high_score" in out.columns
