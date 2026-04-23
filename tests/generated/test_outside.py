"""Tests for the outside transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.outside import transform_outside  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "outside_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_outside_dedupes_by_key():
    out = transform_outside(_frame())
    assert len(out) == 2
    assert "outside_id" in out.columns


def test_transform_outside_adds_flag():
    out = transform_outside(_frame())
    assert "is_high_quantity" in out.columns
