"""Tests for the discover transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.discover import transform_discover  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "discover_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_discover_dedupes_by_key():
    out = transform_discover(_frame())
    assert len(out) == 2
    assert "discover_id" in out.columns


def test_transform_discover_adds_flag():
    out = transform_discover(_frame())
    assert "is_high_value" in out.columns
