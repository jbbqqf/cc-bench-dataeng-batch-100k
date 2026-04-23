"""Tests for the hope transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.hope import transform_hope  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "hope_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_hope_dedupes_by_key():
    out = transform_hope(_frame())
    assert len(out) == 2
    assert "hope_id" in out.columns


def test_transform_hope_adds_flag():
    out = transform_hope(_frame())
    assert "is_high_quantity" in out.columns
