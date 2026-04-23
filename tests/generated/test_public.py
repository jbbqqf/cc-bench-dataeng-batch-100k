"""Tests for the public transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.public import transform_public  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "public_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_public_dedupes_by_key():
    out = transform_public(_frame())
    assert len(out) == 2
    assert "public_id" in out.columns


def test_transform_public_adds_flag():
    out = transform_public(_frame())
    assert "is_high_score" in out.columns
