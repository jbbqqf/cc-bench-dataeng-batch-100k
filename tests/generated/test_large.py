"""Tests for the large transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.large import transform_large  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "large_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_large_dedupes_by_key():
    out = transform_large(_frame())
    assert len(out) == 2
    assert "large_id" in out.columns


def test_transform_large_adds_flag():
    out = transform_large(_frame())
    assert "is_high_amount" in out.columns
