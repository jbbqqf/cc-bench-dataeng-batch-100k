"""Tests for the especially transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.especially import transform_especially  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "especially_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_especially_dedupes_by_key():
    out = transform_especially(_frame())
    assert len(out) == 2
    assert "especially_id" in out.columns


def test_transform_especially_adds_flag():
    out = transform_especially(_frame())
    assert "is_high_score" in out.columns
