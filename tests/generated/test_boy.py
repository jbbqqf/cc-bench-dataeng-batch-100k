"""Tests for the boy transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.boy import transform_boy  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "boy_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_boy_dedupes_by_key():
    out = transform_boy(_frame())
    assert len(out) == 2
    assert "boy_id" in out.columns


def test_transform_boy_adds_flag():
    out = transform_boy(_frame())
    assert "is_high_value" in out.columns
