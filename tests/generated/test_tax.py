"""Tests for the tax transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.tax import transform_tax  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "tax_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_tax_dedupes_by_key():
    out = transform_tax(_frame())
    assert len(out) == 2
    assert "tax_id" in out.columns


def test_transform_tax_adds_flag():
    out = transform_tax(_frame())
    assert "is_high_value" in out.columns
