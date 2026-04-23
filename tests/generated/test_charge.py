"""Tests for the charge transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.charge import transform_charge  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "charge_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_charge_dedupes_by_key():
    out = transform_charge(_frame())
    assert len(out) == 2
    assert "charge_id" in out.columns


def test_transform_charge_adds_flag():
    out = transform_charge(_frame())
    assert "is_high_value" in out.columns
