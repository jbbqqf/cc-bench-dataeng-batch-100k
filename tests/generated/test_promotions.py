"""Tests for the promotions transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.promotions import transform_promotions  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "promotions_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_promotions_dedupes_by_key():
    out = transform_promotions(_frame())
    assert len(out) == 2
    assert "promotions_id" in out.columns


def test_transform_promotions_adds_flag():
    out = transform_promotions(_frame())
    assert "is_high_quantity" in out.columns
