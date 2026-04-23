"""Tests for the clearly transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.clearly import transform_clearly  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "clearly_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_clearly_dedupes_by_key():
    out = transform_clearly(_frame())
    assert len(out) == 2
    assert "clearly_id" in out.columns


def test_transform_clearly_adds_flag():
    out = transform_clearly(_frame())
    assert "is_high_score" in out.columns
