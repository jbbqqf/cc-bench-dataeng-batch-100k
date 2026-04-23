"""Tests for the memory transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.memory import transform_memory  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "memory_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_memory_dedupes_by_key():
    out = transform_memory(_frame())
    assert len(out) == 2
    assert "memory_id" in out.columns


def test_transform_memory_adds_flag():
    out = transform_memory(_frame())
    assert "is_high_amount" in out.columns
