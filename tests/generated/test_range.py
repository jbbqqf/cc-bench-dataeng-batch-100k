"""Tests for the range transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.range import transform_range  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "range_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_range_dedupes_by_key():
    out = transform_range(_frame())
    assert len(out) == 2
    assert "range_id" in out.columns


def test_transform_range_adds_flag():
    out = transform_range(_frame())
    assert "is_high_value" in out.columns
