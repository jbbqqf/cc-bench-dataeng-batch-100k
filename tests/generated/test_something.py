"""Tests for the something transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.something import transform_something  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "something_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_something_dedupes_by_key():
    out = transform_something(_frame())
    assert len(out) == 2
    assert "something_id" in out.columns


def test_transform_something_adds_flag():
    out = transform_something(_frame())
    assert "is_high_amount" in out.columns
