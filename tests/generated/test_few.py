"""Tests for the few transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.few import transform_few  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "few_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_few_dedupes_by_key():
    out = transform_few(_frame())
    assert len(out) == 2
    assert "few_id" in out.columns


def test_transform_few_adds_flag():
    out = transform_few(_frame())
    assert "is_high_score" in out.columns
