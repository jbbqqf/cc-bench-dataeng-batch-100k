"""Tests for the east transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.east import transform_east  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "east_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_east_dedupes_by_key():
    out = transform_east(_frame())
    assert len(out) == 2
    assert "east_id" in out.columns


def test_transform_east_adds_flag():
    out = transform_east(_frame())
    assert "is_high_quantity" in out.columns
