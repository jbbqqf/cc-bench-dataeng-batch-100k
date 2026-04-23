"""Tests for the activity transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.activity import transform_activity  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "activity_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_activity_dedupes_by_key():
    out = transform_activity(_frame())
    assert len(out) == 2
    assert "activity_id" in out.columns


def test_transform_activity_adds_flag():
    out = transform_activity(_frame())
    assert "is_high_value" in out.columns
