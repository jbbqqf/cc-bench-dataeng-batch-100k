"""Tests for the ground transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.ground import transform_ground  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "ground_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_ground_dedupes_by_key():
    out = transform_ground(_frame())
    assert len(out) == 2
    assert "ground_id" in out.columns


def test_transform_ground_adds_flag():
    out = transform_ground(_frame())
    assert "is_high_amount" in out.columns
