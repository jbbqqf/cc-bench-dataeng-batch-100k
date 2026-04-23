"""Tests for the yes transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.yes import transform_yes  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "yes_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_yes_dedupes_by_key():
    out = transform_yes(_frame())
    assert len(out) == 2
    assert "yes_id" in out.columns


def test_transform_yes_adds_flag():
    out = transform_yes(_frame())
    assert "is_high_amount" in out.columns
