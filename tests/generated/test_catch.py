"""Tests for the catch transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.catch import transform_catch  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "catch_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_catch_dedupes_by_key():
    out = transform_catch(_frame())
    assert len(out) == 2
    assert "catch_id" in out.columns


def test_transform_catch_adds_flag():
    out = transform_catch(_frame())
    assert "is_high_value" in out.columns
