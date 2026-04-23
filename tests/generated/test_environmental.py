"""Tests for the environmental transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.environmental import transform_environmental  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "environmental_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_environmental_dedupes_by_key():
    out = transform_environmental(_frame())
    assert len(out) == 2
    assert "environmental_id" in out.columns


def test_transform_environmental_adds_flag():
    out = transform_environmental(_frame())
    assert "is_high_quantity" in out.columns
