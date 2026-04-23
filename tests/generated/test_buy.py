"""Tests for the buy transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.buy import transform_buy  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "buy_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_buy_dedupes_by_key():
    out = transform_buy(_frame())
    assert len(out) == 2
    assert "buy_id" in out.columns


def test_transform_buy_adds_flag():
    out = transform_buy(_frame())
    assert "is_high_value" in out.columns
