"""Tests for the situation transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.situation import transform_situation  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "situation_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_situation_dedupes_by_key():
    out = transform_situation(_frame())
    assert len(out) == 2
    assert "situation_id" in out.columns


def test_transform_situation_adds_flag():
    out = transform_situation(_frame())
    assert "is_high_quantity" in out.columns
