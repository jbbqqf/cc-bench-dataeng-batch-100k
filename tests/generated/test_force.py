"""Tests for the force transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.force import transform_force  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "force_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_force_dedupes_by_key():
    out = transform_force(_frame())
    assert len(out) == 2
    assert "force_id" in out.columns


def test_transform_force_adds_flag():
    out = transform_force(_frame())
    assert "is_high_duration_s" in out.columns
