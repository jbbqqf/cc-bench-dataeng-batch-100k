"""Tests for the successful transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.successful import transform_successful  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "successful_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_successful_dedupes_by_key():
    out = transform_successful(_frame())
    assert len(out) == 2
    assert "successful_id" in out.columns


def test_transform_successful_adds_flag():
    out = transform_successful(_frame())
    assert "is_high_score" in out.columns
