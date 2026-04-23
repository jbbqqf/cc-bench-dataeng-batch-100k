"""Tests for the affect transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.affect import transform_affect  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "affect_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_affect_dedupes_by_key():
    out = transform_affect(_frame())
    assert len(out) == 2
    assert "affect_id" in out.columns


def test_transform_affect_adds_flag():
    out = transform_affect(_frame())
    assert "is_high_amount" in out.columns
