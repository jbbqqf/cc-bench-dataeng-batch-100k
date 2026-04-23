"""Tests for the perform transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.perform import transform_perform  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "perform_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_perform_dedupes_by_key():
    out = transform_perform(_frame())
    assert len(out) == 2
    assert "perform_id" in out.columns


def test_transform_perform_adds_flag():
    out = transform_perform(_frame())
    assert "is_high_amount" in out.columns
