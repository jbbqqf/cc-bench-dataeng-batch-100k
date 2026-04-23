"""Tests for the pattern transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.pattern import transform_pattern  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "pattern_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_pattern_dedupes_by_key():
    out = transform_pattern(_frame())
    assert len(out) == 2
    assert "pattern_id" in out.columns


def test_transform_pattern_adds_flag():
    out = transform_pattern(_frame())
    assert "is_high_amount" in out.columns
