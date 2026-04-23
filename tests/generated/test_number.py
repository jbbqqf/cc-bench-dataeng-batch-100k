"""Tests for the number transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.number import transform_number  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "number_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_number_dedupes_by_key():
    out = transform_number(_frame())
    assert len(out) == 2
    assert "number_id" in out.columns


def test_transform_number_adds_flag():
    out = transform_number(_frame())
    assert "is_high_score" in out.columns
