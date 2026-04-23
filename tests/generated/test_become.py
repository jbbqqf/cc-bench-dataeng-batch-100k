"""Tests for the become transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.become import transform_become  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "become_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_become_dedupes_by_key():
    out = transform_become(_frame())
    assert len(out) == 2
    assert "become_id" in out.columns


def test_transform_become_adds_flag():
    out = transform_become(_frame())
    assert "is_high_amount" in out.columns
