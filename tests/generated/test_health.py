"""Tests for the health transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.health import transform_health  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "health_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_health_dedupes_by_key():
    out = transform_health(_frame())
    assert len(out) == 2
    assert "health_id" in out.columns


def test_transform_health_adds_flag():
    out = transform_health(_frame())
    assert "is_high_amount" in out.columns
