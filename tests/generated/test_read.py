"""Tests for the read transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.read import transform_read  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "read_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_read_dedupes_by_key():
    out = transform_read(_frame())
    assert len(out) == 2
    assert "read_id" in out.columns


def test_transform_read_adds_flag():
    out = transform_read(_frame())
    assert "is_high_quantity" in out.columns
