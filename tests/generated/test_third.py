"""Tests for the third transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.third import transform_third  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "third_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_third_dedupes_by_key():
    out = transform_third(_frame())
    assert len(out) == 2
    assert "third_id" in out.columns


def test_transform_third_adds_flag():
    out = transform_third(_frame())
    assert "is_high_quantity" in out.columns
