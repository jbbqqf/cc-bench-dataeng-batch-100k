"""Tests for the then transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.then import transform_then  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "then_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_then_dedupes_by_key():
    out = transform_then(_frame())
    assert len(out) == 2
    assert "then_id" in out.columns


def test_transform_then_adds_flag():
    out = transform_then(_frame())
    assert "is_high_amount" in out.columns
