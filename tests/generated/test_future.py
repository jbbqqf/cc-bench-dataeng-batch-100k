"""Tests for the future transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.future import transform_future  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "future_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_future_dedupes_by_key():
    out = transform_future(_frame())
    assert len(out) == 2
    assert "future_id" in out.columns


def test_transform_future_adds_flag():
    out = transform_future(_frame())
    assert "is_high_quantity" in out.columns
