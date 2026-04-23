"""Tests for the mean transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.mean import transform_mean  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "mean_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_mean_dedupes_by_key():
    out = transform_mean(_frame())
    assert len(out) == 2
    assert "mean_id" in out.columns


def test_transform_mean_adds_flag():
    out = transform_mean(_frame())
    assert "is_high_score" in out.columns
