"""Tests for the hand transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.hand import transform_hand  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "hand_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_hand_dedupes_by_key():
    out = transform_hand(_frame())
    assert len(out) == 2
    assert "hand_id" in out.columns


def test_transform_hand_adds_flag():
    out = transform_hand(_frame())
    assert "is_high_amount" in out.columns
