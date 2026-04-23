"""Tests for the nothing transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.nothing import transform_nothing  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "nothing_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_nothing_dedupes_by_key():
    out = transform_nothing(_frame())
    assert len(out) == 2
    assert "nothing_id" in out.columns


def test_transform_nothing_adds_flag():
    out = transform_nothing(_frame())
    assert "is_high_score" in out.columns
