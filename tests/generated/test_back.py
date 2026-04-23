"""Tests for the back transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.back import transform_back  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "back_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_back_dedupes_by_key():
    out = transform_back(_frame())
    assert len(out) == 2
    assert "back_id" in out.columns


def test_transform_back_adds_flag():
    out = transform_back(_frame())
    assert "is_high_amount" in out.columns
