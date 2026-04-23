"""Tests for the reviews transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.reviews import transform_reviews  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "reviews_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_reviews_dedupes_by_key():
    out = transform_reviews(_frame())
    assert len(out) == 2
    assert "reviews_id" in out.columns


def test_transform_reviews_adds_flag():
    out = transform_reviews(_frame())
    assert "is_high_duration_s" in out.columns
