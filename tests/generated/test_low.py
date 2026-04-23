"""Tests for the low transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.low import transform_low  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "low_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_low_dedupes_by_key():
    out = transform_low(_frame())
    assert len(out) == 2
    assert "low_id" in out.columns


def test_transform_low_adds_flag():
    out = transform_low(_frame())
    assert "is_high_score" in out.columns
