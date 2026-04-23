"""Tests for the best transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.best import transform_best  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "best_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_best_dedupes_by_key():
    out = transform_best(_frame())
    assert len(out) == 2
    assert "best_id" in out.columns


def test_transform_best_adds_flag():
    out = transform_best(_frame())
    assert "is_high_quantity" in out.columns
