"""Tests for the lot transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.lot import transform_lot  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "lot_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_lot_dedupes_by_key():
    out = transform_lot(_frame())
    assert len(out) == 2
    assert "lot_id" in out.columns


def test_transform_lot_adds_flag():
    out = transform_lot(_frame())
    assert "is_high_quantity" in out.columns
