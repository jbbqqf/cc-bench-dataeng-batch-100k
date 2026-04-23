"""Tests for the wishlist transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.wishlist import transform_wishlist  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "wishlist_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_wishlist_dedupes_by_key():
    out = transform_wishlist(_frame())
    assert len(out) == 2
    assert "wishlist_id" in out.columns


def test_transform_wishlist_adds_flag():
    out = transform_wishlist(_frame())
    assert "is_high_amount" in out.columns
