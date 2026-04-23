"""Tests for the score transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.score import transform_score  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "score_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_score_dedupes_by_key():
    out = transform_score(_frame())
    assert len(out) == 2
    assert "score_id" in out.columns


def test_transform_score_adds_flag():
    out = transform_score(_frame())
    assert "is_high_duration_s" in out.columns
