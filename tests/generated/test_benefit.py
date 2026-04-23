"""Tests for the benefit transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.benefit import transform_benefit  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "benefit_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_benefit_dedupes_by_key():
    out = transform_benefit(_frame())
    assert len(out) == 2
    assert "benefit_id" in out.columns


def test_transform_benefit_adds_flag():
    out = transform_benefit(_frame())
    assert "is_high_quantity" in out.columns
