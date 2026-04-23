"""Tests for the myself transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.myself import transform_myself  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "myself_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_myself_dedupes_by_key():
    out = transform_myself(_frame())
    assert len(out) == 2
    assert "myself_id" in out.columns


def test_transform_myself_adds_flag():
    out = transform_myself(_frame())
    assert "is_high_score" in out.columns
