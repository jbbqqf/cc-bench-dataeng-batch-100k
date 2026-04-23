"""Tests for the level transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.level import transform_level  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "level_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_level_dedupes_by_key():
    out = transform_level(_frame())
    assert len(out) == 2
    assert "level_id" in out.columns


def test_transform_level_adds_flag():
    out = transform_level(_frame())
    assert "is_high_value" in out.columns
