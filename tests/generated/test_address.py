"""Tests for the address transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.address import transform_address  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "address_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_address_dedupes_by_key():
    out = transform_address(_frame())
    assert len(out) == 2
    assert "address_id" in out.columns


def test_transform_address_adds_flag():
    out = transform_address(_frame())
    assert "is_high_quantity" in out.columns
