"""Tests for the new transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.new import transform_new  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "new_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_new_dedupes_by_key():
    out = transform_new(_frame())
    assert len(out) == 2
    assert "new_id" in out.columns


def test_transform_new_adds_flag():
    out = transform_new(_frame())
    assert "is_high_amount" in out.columns
