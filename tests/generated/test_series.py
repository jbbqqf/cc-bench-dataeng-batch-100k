"""Tests for the series transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.series import transform_series  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "series_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_series_dedupes_by_key():
    out = transform_series(_frame())
    assert len(out) == 2
    assert "series_id" in out.columns


def test_transform_series_adds_flag():
    out = transform_series(_frame())
    assert "is_high_quantity" in out.columns
