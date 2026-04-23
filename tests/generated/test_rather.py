"""Tests for the rather transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.rather import transform_rather  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "rather_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_rather_dedupes_by_key():
    out = transform_rather(_frame())
    assert len(out) == 2
    assert "rather_id" in out.columns


def test_transform_rather_adds_flag():
    out = transform_rather(_frame())
    assert "is_high_score" in out.columns
