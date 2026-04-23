"""Tests for the by transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.by import transform_by  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "by_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_by_dedupes_by_key():
    out = transform_by(_frame())
    assert len(out) == 2
    assert "by_id" in out.columns


def test_transform_by_adds_flag():
    out = transform_by(_frame())
    assert "is_high_quantity" in out.columns
