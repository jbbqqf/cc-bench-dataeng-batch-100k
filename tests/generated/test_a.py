"""Tests for the a transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.a import transform_a  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "a_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_a_dedupes_by_key():
    out = transform_a(_frame())
    assert len(out) == 2
    assert "a_id" in out.columns


def test_transform_a_adds_flag():
    out = transform_a(_frame())
    assert "is_high_amount" in out.columns
