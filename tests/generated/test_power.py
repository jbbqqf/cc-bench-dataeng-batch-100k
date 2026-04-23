"""Tests for the power transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.power import transform_power  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "power_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_power_dedupes_by_key():
    out = transform_power(_frame())
    assert len(out) == 2
    assert "power_id" in out.columns


def test_transform_power_adds_flag():
    out = transform_power(_frame())
    assert "is_high_score" in out.columns
