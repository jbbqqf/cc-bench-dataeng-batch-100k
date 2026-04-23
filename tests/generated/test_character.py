"""Tests for the character transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.character import transform_character  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "character_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_character_dedupes_by_key():
    out = transform_character(_frame())
    assert len(out) == 2
    assert "character_id" in out.columns


def test_transform_character_adds_flag():
    out = transform_character(_frame())
    assert "is_high_amount" in out.columns
