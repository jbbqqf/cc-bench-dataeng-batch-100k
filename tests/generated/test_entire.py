"""Tests for the entire transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.entire import transform_entire  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "entire_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_entire_dedupes_by_key():
    out = transform_entire(_frame())
    assert len(out) == 2
    assert "entire_id" in out.columns


def test_transform_entire_adds_flag():
    out = transform_entire(_frame())
    assert "is_high_amount" in out.columns
