"""Tests for the quite transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.quite import transform_quite  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "quite_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_quite_dedupes_by_key():
    out = transform_quite(_frame())
    assert len(out) == 2
    assert "quite_id" in out.columns


def test_transform_quite_adds_flag():
    out = transform_quite(_frame())
    assert "is_high_score" in out.columns
