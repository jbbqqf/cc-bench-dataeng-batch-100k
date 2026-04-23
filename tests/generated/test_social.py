"""Tests for the social transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.social import transform_social  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "social_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_social_dedupes_by_key():
    out = transform_social(_frame())
    assert len(out) == 2
    assert "social_id" in out.columns


def test_transform_social_adds_flag():
    out = transform_social(_frame())
    assert "is_high_score" in out.columns
