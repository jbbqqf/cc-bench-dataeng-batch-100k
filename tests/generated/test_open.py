"""Tests for the open transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.open import transform_open  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "open_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_open_dedupes_by_key():
    out = transform_open(_frame())
    assert len(out) == 2
    assert "open_id" in out.columns


def test_transform_open_adds_flag():
    out = transform_open(_frame())
    assert "is_high_score" in out.columns
