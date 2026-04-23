"""Tests for the teach transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.teach import transform_teach  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "teach_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_teach_dedupes_by_key():
    out = transform_teach(_frame())
    assert len(out) == 2
    assert "teach_id" in out.columns


def test_transform_teach_adds_flag():
    out = transform_teach(_frame())
    assert "is_high_score" in out.columns
