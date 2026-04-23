"""Tests for the college transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.college import transform_college  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "college_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_college_dedupes_by_key():
    out = transform_college(_frame())
    assert len(out) == 2
    assert "college_id" in out.columns


def test_transform_college_adds_flag():
    out = transform_college(_frame())
    assert "is_high_amount" in out.columns
