"""Tests for the beautiful transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.beautiful import transform_beautiful  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "beautiful_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_beautiful_dedupes_by_key():
    out = transform_beautiful(_frame())
    assert len(out) == 2
    assert "beautiful_id" in out.columns


def test_transform_beautiful_adds_flag():
    out = transform_beautiful(_frame())
    assert "is_high_amount" in out.columns
