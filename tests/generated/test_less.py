"""Tests for the less transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.less import transform_less  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "less_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_less_dedupes_by_key():
    out = transform_less(_frame())
    assert len(out) == 2
    assert "less_id" in out.columns


def test_transform_less_adds_flag():
    out = transform_less(_frame())
    assert "is_high_value" in out.columns
