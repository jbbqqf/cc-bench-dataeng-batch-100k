"""Tests for the question transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.question import transform_question  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "question_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_question_dedupes_by_key():
    out = transform_question(_frame())
    assert len(out) == 2
    assert "question_id" in out.columns


def test_transform_question_adds_flag():
    out = transform_question(_frame())
    assert "is_high_score" in out.columns
