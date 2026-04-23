"""Tests for the indeed transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.indeed import transform_indeed  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "indeed_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_indeed_dedupes_by_key():
    out = transform_indeed(_frame())
    assert len(out) == 2
    assert "indeed_id" in out.columns


def test_transform_indeed_adds_flag():
    out = transform_indeed(_frame())
    assert "is_high_amount" in out.columns
