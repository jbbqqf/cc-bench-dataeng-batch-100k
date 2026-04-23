"""Tests for the over transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.over import transform_over  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "over_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_over_dedupes_by_key():
    out = transform_over(_frame())
    assert len(out) == 2
    assert "over_id" in out.columns


def test_transform_over_adds_flag():
    out = transform_over(_frame())
    assert "is_high_amount" in out.columns
