"""Tests for the safe transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.safe import transform_safe  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "safe_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_safe_dedupes_by_key():
    out = transform_safe(_frame())
    assert len(out) == 2
    assert "safe_id" in out.columns


def test_transform_safe_adds_flag():
    out = transform_safe(_frame())
    assert "is_high_score" in out.columns
