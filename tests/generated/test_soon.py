"""Tests for the soon transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.soon import transform_soon  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "soon_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_soon_dedupes_by_key():
    out = transform_soon(_frame())
    assert len(out) == 2
    assert "soon_id" in out.columns


def test_transform_soon_adds_flag():
    out = transform_soon(_frame())
    assert "is_high_amount" in out.columns
