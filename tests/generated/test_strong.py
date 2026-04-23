"""Tests for the strong transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.strong import transform_strong  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "strong_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_strong_dedupes_by_key():
    out = transform_strong(_frame())
    assert len(out) == 2
    assert "strong_id" in out.columns


def test_transform_strong_adds_flag():
    out = transform_strong(_frame())
    assert "is_high_score" in out.columns
