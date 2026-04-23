"""Tests for the street transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.street import transform_street  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "street_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_street_dedupes_by_key():
    out = transform_street(_frame())
    assert len(out) == 2
    assert "street_id" in out.columns


def test_transform_street_adds_flag():
    out = transform_street(_frame())
    assert "is_high_quantity" in out.columns
