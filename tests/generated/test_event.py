"""Tests for the event transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.event import transform_event  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "event_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_event_dedupes_by_key():
    out = transform_event(_frame())
    assert len(out) == 2
    assert "event_id" in out.columns


def test_transform_event_adds_flag():
    out = transform_event(_frame())
    assert "is_high_amount" in out.columns
