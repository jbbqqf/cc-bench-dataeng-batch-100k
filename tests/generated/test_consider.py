"""Tests for the consider transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.consider import transform_consider  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "consider_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_consider_dedupes_by_key():
    out = transform_consider(_frame())
    assert len(out) == 2
    assert "consider_id" in out.columns


def test_transform_consider_adds_flag():
    out = transform_consider(_frame())
    assert "is_high_score" in out.columns
