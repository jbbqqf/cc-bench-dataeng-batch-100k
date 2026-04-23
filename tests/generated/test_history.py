"""Tests for the history transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.history import transform_history  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "history_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_history_dedupes_by_key():
    out = transform_history(_frame())
    assert len(out) == 2
    assert "history_id" in out.columns


def test_transform_history_adds_flag():
    out = transform_history(_frame())
    assert "is_high_score" in out.columns
