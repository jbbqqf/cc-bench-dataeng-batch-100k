"""Tests for the that transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.that import transform_that  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "that_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_that_dedupes_by_key():
    out = transform_that(_frame())
    assert len(out) == 2
    assert "that_id" in out.columns


def test_transform_that_adds_flag():
    out = transform_that(_frame())
    assert "is_high_value" in out.columns
