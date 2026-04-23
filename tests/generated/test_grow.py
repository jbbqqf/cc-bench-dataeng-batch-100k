"""Tests for the grow transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.grow import transform_grow  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "grow_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_grow_dedupes_by_key():
    out = transform_grow(_frame())
    assert len(out) == 2
    assert "grow_id" in out.columns


def test_transform_grow_adds_flag():
    out = transform_grow(_frame())
    assert "is_high_amount" in out.columns
