"""Tests for the find transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.find import transform_find  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "find_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_find_dedupes_by_key():
    out = transform_find(_frame())
    assert len(out) == 2
    assert "find_id" in out.columns


def test_transform_find_adds_flag():
    out = transform_find(_frame())
    assert "is_high_value" in out.columns
