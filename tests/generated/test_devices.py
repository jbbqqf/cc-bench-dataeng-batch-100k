"""Tests for the devices transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.devices import transform_devices  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "devices_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_devices_dedupes_by_key():
    out = transform_devices(_frame())
    assert len(out) == 2
    assert "devices_id" in out.columns


def test_transform_devices_adds_flag():
    out = transform_devices(_frame())
    assert "is_high_quantity" in out.columns
