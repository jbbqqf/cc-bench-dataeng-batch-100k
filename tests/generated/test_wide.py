"""Tests for the wide transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.wide import transform_wide  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "wide_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_wide_dedupes_by_key():
    out = transform_wide(_frame())
    assert len(out) == 2
    assert "wide_id" in out.columns


def test_transform_wide_adds_flag():
    out = transform_wide(_frame())
    assert "is_high_quantity" in out.columns
