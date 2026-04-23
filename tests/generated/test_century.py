"""Tests for the century transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.century import transform_century  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "century_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_century_dedupes_by_key():
    out = transform_century(_frame())
    assert len(out) == 2
    assert "century_id" in out.columns


def test_transform_century_adds_flag():
    out = transform_century(_frame())
    assert "is_high_amount" in out.columns
