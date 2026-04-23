"""Tests for the central transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.central import transform_central  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "central_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_central_dedupes_by_key():
    out = transform_central(_frame())
    assert len(out) == 2
    assert "central_id" in out.columns


def test_transform_central_adds_flag():
    out = transform_central(_frame())
    assert "is_high_score" in out.columns
