"""Tests for the executive transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.executive import transform_executive  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "executive_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_executive_dedupes_by_key():
    out = transform_executive(_frame())
    assert len(out) == 2
    assert "executive_id" in out.columns


def test_transform_executive_adds_flag():
    out = transform_executive(_frame())
    assert "is_high_amount" in out.columns
