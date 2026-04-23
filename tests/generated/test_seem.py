"""Tests for the seem transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.seem import transform_seem  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "seem_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_seem_dedupes_by_key():
    out = transform_seem(_frame())
    assert len(out) == 2
    assert "seem_id" in out.columns


def test_transform_seem_adds_flag():
    out = transform_seem(_frame())
    assert "is_high_value" in out.columns
