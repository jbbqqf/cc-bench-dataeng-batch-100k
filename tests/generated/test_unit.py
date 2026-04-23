"""Tests for the unit transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.unit import transform_unit  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "unit_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_unit_dedupes_by_key():
    out = transform_unit(_frame())
    assert len(out) == 2
    assert "unit_id" in out.columns


def test_transform_unit_adds_flag():
    out = transform_unit(_frame())
    assert "is_high_amount" in out.columns
