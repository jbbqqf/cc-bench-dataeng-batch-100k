"""Tests for the would transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.would import transform_would  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "would_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_would_dedupes_by_key():
    out = transform_would(_frame())
    assert len(out) == 2
    assert "would_id" in out.columns


def test_transform_would_adds_flag():
    out = transform_would(_frame())
    assert "is_high_amount" in out.columns
