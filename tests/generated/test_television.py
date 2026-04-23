"""Tests for the television transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.television import transform_television  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "television_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_television_dedupes_by_key():
    out = transform_television(_frame())
    assert len(out) == 2
    assert "television_id" in out.columns


def test_transform_television_adds_flag():
    out = transform_television(_frame())
    assert "is_high_value" in out.columns
