"""Tests for the world transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.world import transform_world  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "world_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_world_dedupes_by_key():
    out = transform_world(_frame())
    assert len(out) == 2
    assert "world_id" in out.columns


def test_transform_world_adds_flag():
    out = transform_world(_frame())
    assert "is_high_value" in out.columns
