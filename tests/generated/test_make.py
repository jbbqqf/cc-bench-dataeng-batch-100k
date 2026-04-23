"""Tests for the make transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.make import transform_make  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "make_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_make_dedupes_by_key():
    out = transform_make(_frame())
    assert len(out) == 2
    assert "make_id" in out.columns


def test_transform_make_adds_flag():
    out = transform_make(_frame())
    assert "is_high_amount" in out.columns
