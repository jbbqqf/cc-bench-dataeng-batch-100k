"""Tests for the he transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.he import transform_he  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "he_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_he_dedupes_by_key():
    out = transform_he(_frame())
    assert len(out) == 2
    assert "he_id" in out.columns


def test_transform_he_adds_flag():
    out = transform_he(_frame())
    assert "is_high_score" in out.columns
