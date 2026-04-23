"""Tests for the true transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.true import transform_true  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "true_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_true_dedupes_by_key():
    out = transform_true(_frame())
    assert len(out) == 2
    assert "true_id" in out.columns


def test_transform_true_adds_flag():
    out = transform_true(_frame())
    assert "is_high_score" in out.columns
