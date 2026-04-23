"""Tests for the ability transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.ability import transform_ability  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "ability_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_ability_dedupes_by_key():
    out = transform_ability(_frame())
    assert len(out) == 2
    assert "ability_id" in out.columns


def test_transform_ability_adds_flag():
    out = transform_ability(_frame())
    assert "is_high_amount" in out.columns
