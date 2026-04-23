"""Tests for the call transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.call import transform_call  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "call_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_call_dedupes_by_key():
    out = transform_call(_frame())
    assert len(out) == 2
    assert "call_id" in out.columns


def test_transform_call_adds_flag():
    out = transform_call(_frame())
    assert "is_high_amount" in out.columns
