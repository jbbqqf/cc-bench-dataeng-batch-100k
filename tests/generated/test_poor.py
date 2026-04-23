"""Tests for the poor transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.poor import transform_poor  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "poor_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_poor_dedupes_by_key():
    out = transform_poor(_frame())
    assert len(out) == 2
    assert "poor_id" in out.columns


def test_transform_poor_adds_flag():
    out = transform_poor(_frame())
    assert "is_high_quantity" in out.columns
