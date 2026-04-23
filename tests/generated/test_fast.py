"""Tests for the fast transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.fast import transform_fast  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "fast_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_fast_dedupes_by_key():
    out = transform_fast(_frame())
    assert len(out) == 2
    assert "fast_id" in out.columns


def test_transform_fast_adds_flag():
    out = transform_fast(_frame())
    assert "is_high_value" in out.columns
