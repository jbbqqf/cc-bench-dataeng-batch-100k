"""Tests for the value transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.value import transform_value  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "value_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_value_dedupes_by_key():
    out = transform_value(_frame())
    assert len(out) == 2
    assert "value_id" in out.columns


def test_transform_value_adds_flag():
    out = transform_value(_frame())
    assert "is_high_score" in out.columns
