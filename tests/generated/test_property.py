"""Tests for the property transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.property import transform_property  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "property_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_property_dedupes_by_key():
    out = transform_property(_frame())
    assert len(out) == 2
    assert "property_id" in out.columns


def test_transform_property_adds_flag():
    out = transform_property(_frame())
    assert "is_high_quantity" in out.columns
