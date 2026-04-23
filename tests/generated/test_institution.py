"""Tests for the institution transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.institution import transform_institution  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "institution_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_institution_dedupes_by_key():
    out = transform_institution(_frame())
    assert len(out) == 2
    assert "institution_id" in out.columns


def test_transform_institution_adds_flag():
    out = transform_institution(_frame())
    assert "is_high_quantity" in out.columns
