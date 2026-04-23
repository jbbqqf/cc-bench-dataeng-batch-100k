"""Tests for the exactly transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.exactly import transform_exactly  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "exactly_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_exactly_dedupes_by_key():
    out = transform_exactly(_frame())
    assert len(out) == 2
    assert "exactly_id" in out.columns


def test_transform_exactly_adds_flag():
    out = transform_exactly(_frame())
    assert "is_high_amount" in out.columns
