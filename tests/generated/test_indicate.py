"""Tests for the indicate transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.indicate import transform_indicate  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "indicate_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_indicate_dedupes_by_key():
    out = transform_indicate(_frame())
    assert len(out) == 2
    assert "indicate_id" in out.columns


def test_transform_indicate_adds_flag():
    out = transform_indicate(_frame())
    assert "is_high_value" in out.columns
