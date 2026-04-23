"""Tests for the like transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.like import transform_like  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "like_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_like_dedupes_by_key():
    out = transform_like(_frame())
    assert len(out) == 2
    assert "like_id" in out.columns


def test_transform_like_adds_flag():
    out = transform_like(_frame())
    assert "is_high_quantity" in out.columns
