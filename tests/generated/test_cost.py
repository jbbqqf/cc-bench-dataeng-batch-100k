"""Tests for the cost transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.cost import transform_cost  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "cost_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_cost_dedupes_by_key():
    out = transform_cost(_frame())
    assert len(out) == 2
    assert "cost_id" in out.columns


def test_transform_cost_adds_flag():
    out = transform_cost(_frame())
    assert "is_high_duration_s" in out.columns
