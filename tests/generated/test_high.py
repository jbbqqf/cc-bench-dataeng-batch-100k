"""Tests for the high transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.high import transform_high  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "high_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_high_dedupes_by_key():
    out = transform_high(_frame())
    assert len(out) == 2
    assert "high_id" in out.columns


def test_transform_high_adds_flag():
    out = transform_high(_frame())
    assert "is_high_quantity" in out.columns
