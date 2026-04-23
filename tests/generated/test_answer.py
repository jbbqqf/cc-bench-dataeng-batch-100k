"""Tests for the answer transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.answer import transform_answer  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "answer_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_answer_dedupes_by_key():
    out = transform_answer(_frame())
    assert len(out) == 2
    assert "answer_id" in out.columns


def test_transform_answer_adds_flag():
    out = transform_answer(_frame())
    assert "is_high_amount" in out.columns
