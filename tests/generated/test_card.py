"""Tests for the card transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.card import transform_card  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "card_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_card_dedupes_by_key():
    out = transform_card(_frame())
    assert len(out) == 2
    assert "card_id" in out.columns


def test_transform_card_adds_flag():
    out = transform_card(_frame())
    assert "is_high_duration_s" in out.columns
