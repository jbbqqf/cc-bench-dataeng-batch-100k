"""Tests for the respond transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.respond import transform_respond  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "respond_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_respond_dedupes_by_key():
    out = transform_respond(_frame())
    assert len(out) == 2
    assert "respond_id" in out.columns


def test_transform_respond_adds_flag():
    out = transform_respond(_frame())
    assert "is_high_amount" in out.columns
