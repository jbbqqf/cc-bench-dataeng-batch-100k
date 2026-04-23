"""Tests for the quickly transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.quickly import transform_quickly  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "quickly_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_quickly_dedupes_by_key():
    out = transform_quickly(_frame())
    assert len(out) == 2
    assert "quickly_id" in out.columns


def test_transform_quickly_adds_flag():
    out = transform_quickly(_frame())
    assert "is_high_quantity" in out.columns
