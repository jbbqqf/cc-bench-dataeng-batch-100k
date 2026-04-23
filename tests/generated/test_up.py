"""Tests for the up transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.up import transform_up  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "up_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_up_dedupes_by_key():
    out = transform_up(_frame())
    assert len(out) == 2
    assert "up_id" in out.columns


def test_transform_up_adds_flag():
    out = transform_up(_frame())
    assert "is_high_value" in out.columns
