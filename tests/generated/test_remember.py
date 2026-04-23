"""Tests for the remember transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.remember import transform_remember  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "remember_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_remember_dedupes_by_key():
    out = transform_remember(_frame())
    assert len(out) == 2
    assert "remember_id" in out.columns


def test_transform_remember_adds_flag():
    out = transform_remember(_frame())
    assert "is_high_score" in out.columns
