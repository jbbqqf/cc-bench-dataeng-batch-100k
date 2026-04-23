"""Tests for the father transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.father import transform_father  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "father_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_father_dedupes_by_key():
    out = transform_father(_frame())
    assert len(out) == 2
    assert "father_id" in out.columns


def test_transform_father_adds_flag():
    out = transform_father(_frame())
    assert "is_high_quantity" in out.columns
