"""Tests for the through transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.through import transform_through  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "through_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_through_dedupes_by_key():
    out = transform_through(_frame())
    assert len(out) == 2
    assert "through_id" in out.columns


def test_transform_through_adds_flag():
    out = transform_through(_frame())
    assert "is_high_quantity" in out.columns
