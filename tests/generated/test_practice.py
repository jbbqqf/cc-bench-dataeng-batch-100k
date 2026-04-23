"""Tests for the practice transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.practice import transform_practice  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "practice_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_practice_dedupes_by_key():
    out = transform_practice(_frame())
    assert len(out) == 2
    assert "practice_id" in out.columns


def test_transform_practice_adds_flag():
    out = transform_practice(_frame())
    assert "is_high_score" in out.columns
