"""Tests for the just transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.just import transform_just  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "just_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_just_dedupes_by_key():
    out = transform_just(_frame())
    assert len(out) == 2
    assert "just_id" in out.columns


def test_transform_just_adds_flag():
    out = transform_just(_frame())
    assert "is_high_amount" in out.columns
